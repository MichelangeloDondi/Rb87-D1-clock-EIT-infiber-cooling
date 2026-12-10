# 0. EIT cooling theory

<!-- begin nav -->
[All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [1. Three-level model →](../01_three_level/README.md)
<!-- end nav -->

This chapter derives cooling by electromagnetically induced transparency (EIT) of the axial motion of ⁸⁷Rb on the D1 line, in six steps, for a reader who knows the two-level atom and has not met EIT. Each closed form is written once, in [`core/dressed.py`](../core/dressed.py), derived in the [appendix](APPENDIX.md) and checked against an exact computation ([validation](VALIDATION.md)).

1. **[The two-level atom](#motivation-and-the-two-level-atom).** Far from resonance, light shifts the ground state by Ω²/4D and broadens it only by ΓΩ²/4D².
2. **[The Λ system](#the-λ-system-its-dark-and-dressed-states).** The two excitation paths of the dark state cancel. The control dresses the other ground state into a narrow resonance δ₊ ≃ Ω²/4Δ above the dark state, of width γ₊ ≃ Γδ₊/Δ: the probe sees a Fano profile, zero at two-photon resonance and peaked at δ₊.
3. **[The motion](#the-motion-and-its-sidebands) and [the cooling](#cooling-rates-limit-and-dynamics).** Counter-propagating beams couple the dark state to the motion. The cooling and heating rates are the spectrum at the motional sidebands, A∓ = (2η)²S(±ω_z), and with δ₊ = ω_z the stationary ⟨n⟩ is (Γ/4Δ)².
4. **[The D1 line](#the-d1-line-of-⁸⁷rb).** The clock pair |1,−1⟩, |2,+1⟩ moves alike in a field, two thirds of the decays of |2′,0⟩ leave it, and the lattice light shifts the line by <!--v:U_D1-->31.29<!--/v--> MHz.
5. **[The magnetic field](#the-magnetic-field-and-its-two-optima).** The tones drive a second Λ system, whose two-photon resonance moves by <!--v:dz_slope-->1.40<!--/v--> kHz/mG. Near <!--v:B7-->+59 mG<!--/v--> both narrow resonances lie on the red sideband. At <!--v:high_B-->+30.0 G<!--/v-->, μ_B B ≈ ħΔ, the tones empty the sublevels into which the atoms leak, with <!--v:high_factor-->1.58<!--/v--> times the ⟨n⟩ and a robust field. The choice is one of engineering.
6. **[Four paths](#four-paths-in-two-λ-systems).** Each Λ system reaches its excited state through F′ = 2 and F′ = 1 with opposite coupling ratios, which leaves no exact dark state. Closed forms explain the Fano figures of chapters 6 and 7.

<!-- begin illustration -->
| quantity | value |
|---|---|
| natural linewidth Γ/2π | 5.75 MHz |
| axial trap frequency ω_z/2π | 301.24 kHz |
| Lamb–Dicke parameter η, and 2η for the counter-propagating fields | 0.110, 0.220 |
| detuning Δ/2π | 250 MHz |
| probe ratio Ω_p/Ω_c | 0.015 |
| control and probe at the cooling condition, Ω_c/2π and Ω_p/2π | 17.36 MHz, 0.260 MHz |
| narrow dressed state: δ₊/2π, γ₊/2π | 301.24 kHz, 6.91 kHz |
| cooling and heating rates A₋, A₊ | 3.58 × 10³ s⁻¹, 1.18 × 10⁻¹ s⁻¹ |
| stationary ⟨n⟩ = (Γ/4Δ)² | 3.3 × 10⁻⁵ |
<!-- end illustration -->

*Table 0.1. The closed forms at Δ/2π = <!--v:Delta-->250<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio-->0.015<!--/v-->, at the cooling condition, for an atom in the dark state |D⟩, Eq. (0.6), here |g₁⟩ = |F = 1, m_F = −1⟩ but for a population (Ω_p/Ω)² in |g₂⟩.*

<!-- begin contents -->
**Contents:** [Motivation and the two-level atom](#motivation-and-the-two-level-atom) · [The Λ system, its dark and dressed states](#the-λ-system-its-dark-and-dressed-states) · [The motion and its sidebands](#the-motion-and-its-sidebands) · [Cooling rates, limit and dynamics](#cooling-rates-limit-and-dynamics) · [The D1 line of ⁸⁷Rb](#the-d1-line-of-⁸⁷rb) · [The magnetic field and its two optima](#the-magnetic-field-and-its-two-optima) · [Four paths in two Λ systems](#four-paths-in-two-λ-systems)
<!-- end contents -->

## Motivation and the two-level atom

### 0.1 Motivation

An atom confined in a harmonic potential of frequency ω_z absorbs light on a carrier, which leaves its motional state unchanged, and on motional sidebands displaced by multiples of ω_z, which add or remove motional quanta. Resolved-sideband cooling drives the red sideband selectively and requires a transition narrower than the trap frequency [1, 2]. For the D1 line of ⁸⁷Rb in the lattice of this study, the natural linewidth Γ/2π = <!--v:Gamma-->5.75<!--/v--> MHz exceeds the axial trap frequency ω_z/2π = <!--v:omega_z-->301.24<!--/v--> kHz by a factor of <!--v:Gamma_over_wz-->19<!--/v-->, so the sidebands are not resolved. Cooling by electromagnetically induced transparency (EIT) creates a resolved resonance on this broad transition through the interference of two excitation paths [3, 4, 5]. It was first demonstrated with a trapped ion [6] and has since cooled long strings of ions [7] and neutral atoms in an optical lattice [8].

The chapter builds the theory in six steps, for a reader who knows quantum mechanics and the two-level atom and has not met EIT. This section recalls the driven two-level atom (Sect. 0.2). The Λ system follows, with its dark and dressed states and its Fano profile ([Sects. 0.3 to 0.6](#the-λ-system-its-dark-and-dressed-states)), then the coupling of the dark state to the motion ([Sects. 0.7 to 0.9](#the-motion-and-its-sidebands)) and the cooling it produces ([Sects. 0.10 to 0.14](#cooling-rates-limit-and-dynamics)). The last three steps carry the theory to ⁸⁷Rb: the sublevels of its D1 line ([Sects. 0.15 to 0.19](#the-d1-line-of-⁸⁷rb)), the magnetic field and the second Λ system that the same light drives ([Sects. 0.20 to 0.24](#the-magnetic-field-and-its-two-optima)), and the interference of the paths through the two excited hyperfine levels ([Sects. 0.25 to 0.28](#four-paths-in-two-λ-systems)). Each section ends with a short discussion, and the [appendix](APPENDIX.md) derives what the sections state as results.

### 0.2 The driven two-level atom

A two-level atom, with a ground state |g⟩ and an excited state |e⟩ separated by ħω₀, is driven by a laser field of frequency ω. The field couples the two states through the electric dipole of the transition, with the Rabi frequency Ω, the matrix element of the dipole along the polarization of the field times the field amplitude, divided by ħ. In the frame rotating at ω, and without the terms that oscillate at 2ω (the rotating-wave approximation), the Hamiltonian is

```math
\frac{H}{\hbar} = D|g\rangle\langle g| + \frac{\Omega}{2}\left(|e\rangle\langle g| + |g\rangle\langle e|\right), \qquad (0.1)
```

with D = ω − ω₀ the detuning, positive above resonance (blue). In this frame |g⟩, together with one photon of the field, lies ħD above |e⟩, and the coupling mixes the two states ([Appendix A](APPENDIX.md#a-the-two-level-atom-in-the-rotating-frame)). Its eigenstates, the dressed states of the two-level atom, have the energies

```math
E_\pm = \hbar\frac{D \pm \sqrt{D^2 + \Omega^2}}{2}. \qquad (0.2)
```

The coupling pushes the two levels apart, and at D = 0 they are split by ħΩ (Fig. 0.1a). Far from resonance, |D| ≫ Ω, the dressed state that continues |g⟩ is shifted by ħ(√(D² + Ω²) − |D|)/2 ≃ ħΩ²/4D, upward for a blue detuning and downward for a red one, and holds the excited-state population (Ω/2D)². This is the light shift, or AC Stark shift. The lattice light shifts every sublevel of the study in this way, and every off-resonant tone shifts the sublevels it couples.

The excited state decays at the rate Γ. The optical Bloch equations add this decay to Eq. (0.1), and in their stationary state the atom scatters photons at the rate [9]

```math
\Gamma_\mathrm{sc} = \Gamma\rho_{ee} = \frac{\Gamma}{2}\frac{s}{1 + s}, \qquad s = \frac{2\Omega^2}{\Gamma^2 + 4D^2}, \qquad (0.3)
```

with ρ_ee the excited-state population and s the saturation parameter. For a weak drive, s ≪ 1, the scattering rate is the Lorentzian Γ(Ω/2)²/(D² + Γ²/4) of full width Γ, whose peak Ω²/Γ on resonance is the unit S₀ of the excitation spectra of this study. Far from resonance it falls as ΓΩ²/4D², faster than the light shift, and the ratio of the two is |D|/Γ (Fig. 0.1b). A far-detuned drive therefore shifts the ground state by much more than it broadens it [10].

![The driven two-level atom](images/fig1_two_level.png)

*__Fig. 0.1. The driven two-level atom.__ (a) The energies of the dressed states, Eq. (0.2), against the detuning, for the Rabi frequency Ω/2π = <!--v:Omega_c-->17.36<!--/v--> MHz of the control in Table 0.1, with the uncoupled states |g⟩ and |e⟩ (dashed). (b) At the same Rabi frequency, the light shift of the ground state, Eq. (0.2), and the scattering rate, Eq. (0.3), against the detuning, with their far-detuned limits Ω²/4D and ΓΩ²/4D² (dotted). At D/2π = <!--v:Delta-->250<!--/v--> MHz, the detuning of Table 0.1 (vertical line), the light shift is <!--v:tl_shift-->301.17<!--/v--> kHz, close to the axial trap frequency ω_z/2π (dashed), and the scattering rate is Γ_sc/2π = <!--v:tl_rate-->6.92<!--/v--> kHz, close to the width γ₊/2π = <!--v:width-->6.91<!--/v--> kHz of the narrow resonance of Table 0.1 (dots).*

**Discussion.** A two-level atom offers either strong scattering, near resonance, or a light shift with little scattering, far from it. Doppler cooling uses the first, and Γ sets its limit. The ground state dressed by a far-detuned drive is a level whose shift, Ω²/4D, and width, ΓΩ²/4D², are set by the drive, and whose width can be made much smaller than Γ. At the settings of Table 0.1 its shift equals the trap frequency, and its width is <!--v:tl_narrow-->44<!--/v--> times smaller than ω_z (Fig. 0.1b). EIT cooling uses such a level as its narrow resonance: in the Λ system of the next section the control dresses one ground state in exactly this way, and the interference of two excitation paths keeps the atom in a third state, dark to the light, from which only its motion can excite it.

### References

1. D. Leibfried, R. Blatt, C. Monroe, and D. Wineland, Rev. Mod. Phys. **75**, 281 (2003).
2. J. Eschner, G. Morigi, F. Schmidt-Kaler, and R. Blatt, J. Opt. Soc. Am. B **20**, 1003 (2003).
3. G. Morigi, J. Eschner, and C. H. Keitel, Phys. Rev. Lett. **85**, 4458 (2000).
4. G. Morigi, Phys. Rev. A **67**, 033402 (2003).
5. M. Fleischhauer, A. Imamoglu, and J. P. Marangos, Rev. Mod. Phys. **77**, 633 (2005).
6. C. F. Roos, D. Leibfried, A. Mundt, F. Schmidt-Kaler, J. Eschner, and R. Blatt, Phys. Rev. Lett. **85**, 5547 (2000).
7. R. Lechner, C. Maier, C. Hempel, P. Jurcevic, B. P. Lanyon, T. Monz, M. Brownnutt, R. Blatt, and C. F. Roos, Phys. Rev. A **93**, 053401 (2016).
8. E. Haller, J. Hudson, A. Kelly, D. A. Cotta, B. Peaudecerf, G. D. Bruce, and S. Kuhr, Nat. Phys. **11**, 738 (2015).
9. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), available online at https://steck.us/alkalidata.
10. R. Grimm, M. Weidemüller, and Y. B. Ovchinnikov, Adv. At. Mol. Opt. Phys. **42**, 95 (2000).

## The Λ system, its dark and dressed states

### 0.3 The Λ system

The atom of EIT has two ground states, |g₁⟩ and |g₂⟩, and one excited state |e⟩ that decays at the rate Γ, into |g₁⟩ with the branching ratio b₁ and into |g₂⟩ with b₂. In the closed Λ system of chapters 0 to 2, b₁ + b₂ = 1. A weak probe of Rabi frequency Ω_p drives |g₁⟩ → |e⟩, and a strong control of Rabi frequency Ω_c drives |g₂⟩ → |e⟩. In ⁸⁷Rb the two ground states belong to the hyperfine levels F = 1 and F = 2, <!--v:hfs_GHz-->6.83<!--/v--> GHz apart, so that each field drives only its own transition. In the frame rotating at the two optical frequencies, each ground state stands at the detuning of its field, as |g⟩ does in Eq. (0.1):

```math
\frac{H_A}{\hbar} = (\Delta + \delta)|g_1\rangle\langle g_1| + \Delta|g_2\rangle\langle g_2| + \frac{\Omega_p}{2}\left(|e\rangle\langle g_1| + |g_1\rangle\langle e|\right) + \frac{\Omega_c}{2}\left(|e\rangle\langle g_2| + |g_2\rangle\langle e|\right), \qquad (0.4)
```

where Δ is the detuning of the control from |g₂⟩ → |e⟩, positive above resonance, and δ is the two-photon detuning, the detuning of the probe minus that of the control. At δ = 0 the frequency difference of the two fields equals that of the two ground states: the pair of fields is resonant with the Raman transition |g₁⟩ → |g₂⟩, and the two ground states are degenerate in this frame.

**Discussion.** Each field alone is a two-level drive of Sect. 0.2, detuned by Δ. What is new is that the two fields share the excited state, so that the atom can reach |e⟩ along two paths, and that at δ = 0 the two ground states are degenerate, so that any superposition of them is an eigenstate of the uncoupled Hamiltonian.

### 0.4 Dark and bright states, and the interference of two paths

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

![The two excitation paths of a ground-state superposition](images/fig2_interference.png)

*__Fig. 0.2. The two excitation paths and their interference.__ (a) The amplitude of the path of the probe, Ω_pc₁/2, the real part of the amplitude of the path of the control, Ω_cc₂/2, and the modulus of their sum, Eq. (0.5), for the superposition with |c₁/c₂| = Ω_c/Ω_p and the relative phase Φ of c₂ and c₁, in units of Ω_pΩ_c/2Ω. The sum vanishes at Φ = π, the dark state, and is largest at Φ = 0, the bright state. (b) The amplitude with which the light excites the state dark at z = 0, against the position z of the atom along the axis in units of λ, for counter-propagating and co-propagating probe and control, in units of Ω_pΩ_c/Ω. The dotted line marks the harmonic length z₀ = <!--v:z0_nm-->13.9<!--/v--> nm of the axial motion in the lattice (Sect. 0.7).*

**Discussion.** The dark state is a property of the pair of fields, set by the ratio and the relative phase of their Rabi frequencies. The motion of the atom changes the relative phase, and with it the darkness, only when the fields counter-propagate. This is the coupling between the dark state and the motion on which the cooling rests ([Sect. 0.8](#08-the-coupling-of-the-dark-state-to-the-motion)).

### 0.5 Dressed states and the Autler–Townes doublet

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

![Energies and widths of the dressed states](images/fig3_dressed_states.png)

*__Fig. 0.3. Energies and widths of the dressed states.__ (a) The energies of the narrow and the broad dressed state from the dark state, in units of Δ, against Ω/Δ. At large Ω they approach the Autler–Townes doublet ±Ω/2 around −Δ/2 (dotted), at small Ω the narrow state lies Ω²/4Δ above the dark state and the broad one as much below |e⟩. The vertical line marks the cooling condition at the settings of Table 0.1, Ω/Δ = <!--v:x_condition-->0.069<!--/v-->. (b) At Δ/2π = <!--v:Delta-->250<!--/v--> MHz, against the Rabi frequency: the light shift δ₊ of the narrow state, Eq. (0.10), with its limit Ω²/4Δ (dotted), and the widths γ₊ and γ₋ of the two dressed states, Eq. (0.11). The dashed line marks ω_z and the vertical line the cooling condition, Eq. (0.26).*

![Excitation spectra from the Autler–Townes doublet to the narrow resonance](images/fig4_autler_townes.png)

*__Fig. 0.4. From the Autler–Townes doublet to the narrow resonance.__ The excitation rate of an atom in |g₁⟩ by a weak probe, Eq. (0.13), against the two-photon detuning, in units of S₀ = Ω_p²/Γ, with the control of Table 0.1, Ω_c/2π = <!--v:Omega_c-->17.36<!--/v--> MHz, and without the control (dotted). (a) On resonance, Δ = 0: two lines of height S₀ and width Γ/2 at δ = ±Ω_c/2, and the dark resonance between them. (b) At Δ/2π = <!--v:Delta-->250<!--/v--> MHz: the broad line near δ = −Δ and the narrow line at δ = δ₊.*

**Discussion.** EIT cooling works far from resonance, where the narrow line is the dressed ground state |g₂⟩ ≃ |B⟩: its position, δ₊ ≃ Ω²/4Δ, and its width, γ₊ ≃ Γδ₊/Δ, are both set by the control, so that the control places a resonance of width γ₊ ≪ Γ wherever it is needed. At the cooling condition of Table 0.1 the narrow line lies at δ₊ = ω_z and is <!--v:width-->6.91<!--/v--> kHz wide.

### 0.6 The excitation spectrum and the Fano profile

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

![The Fano profile of the dark resonance](images/fig5_fano.png)

*__Fig. 0.5. The Fano profile, built from its two resonances.__ At the settings of Table 0.1, against the two-photon detuning. (a) The modulus of the amplitude of each dressed state, (Ω_p/2)²r±/(Δ + δ − λ±) of Eq. (0.14), and of their sum A, in units of S₀/2. (b) Their phases, those of the response −A, which turn from 0 to π across each resonance. (c) The excitation rate S(δ), Eq. (0.13), and its form near the narrow resonance, Eq. (0.16), with its values at the red sideband (▼), δ = +ω_z, where the motion samples it to cool, and at the blue sideband (▲), δ = −ω_z, where it samples it to heat (Sect. 0.10). The vertical lines mark δ = −ω_z, 0 and +ω_z.*

**Discussion.** The spectrum of Eq. (0.13) is all that the probe can do to an atom held still: nothing at δ = 0, the full strength S₀ of the transition within γ₊ of δ₊, and the weak wing S₀(Γ/2Δ)² elsewhere. At the settings of Table 0.1 the spectrum at δ₊ = +ω_z is <!--v:red-->1.000<!--/v--> S₀, and at −ω_z it is <!--v:blue-->3.31 × 10⁻⁵<!--/v--> S₀. [Section 0.10](#010-cooling-and-heating-rates) shows that the motion samples the spectrum exactly at these two points. The chapters on the D1 line compute the same profile for the full atom, with more resonances, and draw it in the representation of Fig. 0.5 ([Sect. 0.28](#028-reading-the-fano-figures-of-chapters-6-and-7)).

### References

1. M. Fleischhauer, A. Imamoglu, and J. P. Marangos, Rev. Mod. Phys. **77**, 633 (2005).
2. C. Cohen-Tannoudji, J. Dupont-Roc, and G. Grynberg, *Atom–Photon Interactions* (Wiley, New York, 1992).
3. U. Fano, Phys. Rev. **124**, 1866 (1961).
4. B. Lounis and C. Cohen-Tannoudji, J. Phys. II France **2**, 579 (1992).
5. S. H. Autler and C. H. Townes, Phys. Rev. **100**, 703 (1955).

## The motion and its sidebands

### 0.7 The trapped atom and its motional sidebands

The lattice confines the atom along the fiber axis z in a potential that is harmonic near its minimum, of frequency ω_z, with the levels |n⟩ of energy nħω_z, the annihilation operator a and the harmonic length z₀ = (ħ/2mω_z)^{1/2}, the rms extent of the ground level, with m the mass of the atom. A photon of wave number k absorbed or emitted along the axis multiplies the motional state by e^{±ikz} = e^{±iη(a + a†)}, with the Lamb–Dicke parameter η = kz₀, and connects |n⟩ to every |n′⟩. η² is the ratio of the recoil energy ħ²k²/2m of one photon to ħω_z, and η = <!--v:eta-->0.110<!--/v--> for one photon of wavelength λ = <!--v:wavelength-->795<!--/v--> nm in the lattice of this study. In the Lamb–Dicke regime, η²(2n + 1) ≪ 1, the atom is confined to a small fraction of the wavelength, and a photon leaves n unchanged in most events, on the carrier, and changes it by one quantum with a probability of order η²n on the red sideband, n → n − 1, or η²(n + 1) on the blue sideband, n → n + 1. Changes by two or more quanta are of higher order in η [1, 2].

With the motion, the Hamiltonian of the Λ system in the frame of Eq. (0.4) becomes

```math
\begin{aligned}
\frac{H}{\hbar} = {} & (\Delta + \delta)|g_1\rangle\langle g_1| + \Delta|g_2\rangle\langle g_2| + \omega_z a^\dagger a \\
& + \frac{\Omega_p}{2}\left(|e\rangle\langle g_1|e^{-i\eta(a + a^\dagger)} + \mathrm{h.c.}\right) + \frac{\Omega_c}{2}\left(|e\rangle\langle g_2|e^{i\eta(a + a^\dagger)} + \mathrm{h.c.}\right), \qquad (0.17)
\end{aligned}
```

for a probe along −z and a control along +z. In the dressed-atom picture [3], the three states |g₁, N_p + 1, N_c⟩, |g₂, N_p, N_c + 1⟩ and |e, N_p, N_c⟩, with N_p and N_c photons in the probe and control modes, form a manifold, and Eq. (0.17) is the Hamiltonian within one manifold, while spontaneous emission couples adjacent manifolds. The state of atom and motion evolves under the master equation

```math
\dot\rho = -\frac{i}{\hbar}[H, \rho] + \Gamma\sum_{j=1,2} b_j \int_{-1}^{1} du \mathcal{N}(u) e^{-i\eta u(a + a^\dagger)}|g_j\rangle\langle e|\rho|e\rangle\langle g_j|e^{i\eta u(a + a^\dagger)} - \frac{\Gamma}{2}\left\{|e\rangle\langle e|, \rho\right\}, \qquad (0.18)
```

in which the emitted photon imparts the recoil ηu along the axis, with its projection u = cos ϑ on the axis distributed as 𝒩(u) by the dipole pattern of the transition. Chapter 1 solves Eq. (0.18) as it stands. This chapter expands it in η.

**Where the sidebands lie in the spectrum.** A transition from |D, n⟩ to an excited state with n − 1 quanta releases the motional energy ħω_z, which adds to the energy that the light brings. An atom in the dark state at δ = 0 is therefore excited on its red sideband as an atom at rest would be at δ = +ω_z, and on its blue sideband as at δ = −ω_z: the motion samples the spectrum of Eq. (0.13) at δ = ±ω_z (Fig. 0.5c). The sideband that removes a quantum is called red after the two-level atom, whose drive must be tuned below the transition to reach it. In the spectrum of the Λ system it lies above the dark resonance, on the side of the narrow resonance for Δ > 0.

**Discussion.** The axial trap frequency ω_z/2π = <!--v:omega_z-->301.24<!--/v--> kHz is <!--v:Gamma_over_wz-->19<!--/v--> times smaller than Γ/2π, so the bare transition cannot tell the carrier from the sidebands. The narrow resonance of Sect. 0.5, <!--v:width-->6.91<!--/v--> kHz wide at the settings of Table 0.1, can.

### 0.8 The coupling of the dark state to the motion

The light acts on the motion through the momentum that it transfers to the atom. In the two-photon transition between the ground states, the absorption of a probe photon followed by the stimulated emission of a control photon, this momentum is ħ(k_p − k_c): 2ħk for counter-propagating fields and almost zero for co-propagating ones. It decides whether the light cools. EIT itself does not need it, since co-propagating fields make the atom just as transparent. Cooling needs a dark state that changes with the position of the atom, which only counter-propagating fields give (Fig. 0.2b).

The dark state |D⟩ of Eq. (0.6), defined with the phases of the fields at z = 0, couples to |e⟩ through the two terms of Eq. (0.17) that carry the motion. Its two paths now carry the phase factors of the two fields, and their sum is, exactly,

```math
\frac{\langle e, n'|H|D, n\rangle}{\hbar} = \frac{\Omega_p\Omega_c}{2\Omega}\langle n'|e^{-i\eta(a + a^\dagger)} - e^{i\eta(a + a^\dagger)}|n\rangle = -i\frac{\Omega_p\Omega_c}{\Omega}\langle n'|\sin[\eta(a + a^\dagger)]|n\rangle. \qquad (0.19)
```

The operator sin[η(a + a†)] is odd in the position, and the harmonic levels alternate in parity, so that Eq. (0.19) vanishes whenever n′ − n is even: the dark state has no carrier at any order in η, and its sidebands change n by an odd number of quanta (Fig. 0.6a). In the Lamb–Dicke regime sin[η(a + a†)] ≃ η(a + a†), and the motion couples |D, n⟩ to |e, n − 1⟩ and |e, n + 1⟩ with the amplitudes √n V and √(n + 1) V, where

```math
V^2 = \frac{(2\eta)^2\Omega_p^2\Omega_c^2}{4\Omega^2}. \qquad (0.20)
```

The two paths contribute equally, which doubles the Lamb–Dicke parameter: the effective Lamb–Dicke parameter of the dark state is 2η = <!--v:eta2-->0.220<!--/v-->, and the expansion requires (2η)²(2⟨n⟩ + 1) ≪ 1. Written as an operator on the motion, the coupling to first order in η is

```math
\frac{H_1}{\hbar} = (a + a^\dagger) F, \qquad F = -\frac{i\eta\Omega_p}{2}|e\rangle\langle g_1| + \frac{i\eta\Omega_c}{2}|e\rangle\langle g_2| + \mathrm{h.c.}, \qquad (0.21)
```

and F|D⟩ = −i(2ηΩ_pΩ_c/2Ω)|e⟩: acting on the dark state, the two terms of F add, where at zeroth order in η they cancel.

**Co-propagating fields do not cool.** If the probe and the control propagated in the same direction, k_p − k_c would be only the difference of their wave numbers, a fraction <!--v:co_fraction-->1.8 × 10⁻⁵<!--/v--> of k: the ratio of the ground hyperfine splitting, <!--v:hfs_GHz-->6.83<!--/v--> GHz, to the optical frequency, <!--v:optical_THz-->377<!--/v--> THz. The effective Lamb–Dicke parameter, 2η for counter-propagating fields, would fall by half this fraction, and the cooling rate, which scales with its square, by <!--v:co_factor-->8.2 × 10⁻¹¹<!--/v-->: from W = <!--v:W_counter-->3.6 × 10³<!--/v--> s⁻¹ at the settings of [Table 0.1](README.md) to <!--v:W_co-->2.9 × 10⁻⁷<!--/v--> s⁻¹, a time constant of <!--v:co_days-->39<!--/v--> days. The dark state would be the same at every position of the atom, and the light could no longer remove motional quanta through it. A perfect three-level atom would sit in this dark state and keep its motional state, whereas a real atom scatters some light out of it, through its other levels and the off-resonant tones, and each scattered photon kicks it, so that the motion only heats. The master equation of the three-level atom with its axial motion, Eq. (0.18) and the model of chapter 1, confirms the first at the settings of Table 0.1: in 10 ms ⟨n⟩ falls from <!--v:dir_start-->1.62<!--/v--> to <!--v:dir_counter-->1.2 × 10⁻⁴<!--/v--> with counter-propagating fields and stays at <!--v:dir_co-->1.62<!--/v--> with co-propagating ones (Fig. 0.6b). In a hollow-core fiber the two beams can only be co- or counter-propagating, and only the counter-propagating configuration cools.

![The coupling of the dark state to the motion](images/fig6_motion.png)

*__Fig. 0.6. The coupling of the dark state to the motion.__ (a) The squared modulus of the coupling of |D, n⟩ to |e, n′⟩, Eq. (0.19), in units of (Ω_pΩ_c/2Ω)², against the axial level n, with the exact recoil operator and η = <!--v:eta-->0.110<!--/v-->: on the first sidebands, n′ = n ∓ 1, against its lowest order in η, (2η)²n and (2η)²(n + 1), and on the third sidebands, n′ = n ∓ 3. The carrier, n′ = n, vanishes exactly. (b) ⟨n⟩ against time from the default initial temperature, from the master equation of chapter 1 at the settings of Table 0.1, with the probe and the control counter-propagating and co-propagating.*

**Discussion.** The dark state is dark only for an atom at rest at its reference position: the motion makes it bright on the motional sidebands, through the momentum 2ħk of the two-photon transition, and nowhere else. Every transition out of it therefore changes the motional state, and the narrow resonance decides in which direction (Sect. 0.10). The parity argument holds for any trap symmetric under z → −z, the lattice site of chapter 2 included.

### 0.9 Why the radial motion is not cooled

The lattice confines the atom along the axis within a fraction of its <!--v:period-->532<!--/v--> nm period, but across the fiber only by the intensity profile of the guided mode, which gives the radial trap frequency ω_r/2π = <!--v:omega_r-->3.3<!--/v--> kHz, <!--v:ratio_r-->91<!--/v--> times lower than ω_z. Beams crossing the fiber, which the cladding of a hollow-core fiber does not admit, would still not cool this motion, for two reasons. First, it is far from the Lamb–Dicke regime: η_r = η√(ω_z/ω_r) = <!--v:eta_r-->1.05<!--/v-->, and at <!--v:T_r-->200<!--/v--> µK the radial levels hold ⟨n_r⟩ = <!--v:n_r-->1252<!--/v--> quanta on average, so that η_r²(2⟨n_r⟩ + 1) = <!--v:ld_r-->2737<!--/v-->. The atom moves over many wavelengths, and each photon changes n_r by about η_r² ≈ 1 quantum on average, with a broad spread, instead of exciting one sideband. Second, the sidebands are not resolved: they lie ω_r from the carrier, closer than the width of the narrow resonance, γ₊/2π = <!--v:width-->6.91<!--/v--> kHz at the settings of Table 0.1 and wider at the optima of the later chapters, which therefore cannot favor the red one.

**Discussion.** In the scheme of this study the radial motion keeps the temperature that the molasses gives it, and the scattered photons heat it. Chapters 9 and 10 compute both effects.

### References

1. D. Leibfried, R. Blatt, C. Monroe, and D. Wineland, Rev. Mod. Phys. **75**, 281 (2003).
2. J. Eschner, G. Morigi, F. Schmidt-Kaler, and R. Blatt, J. Opt. Soc. Am. B **20**, 1003 (2003).
3. C. Cohen-Tannoudji, J. Dupont-Roc, and G. Grynberg, *Atom–Photon Interactions* (Wiley, New York, 1992).

## Cooling rates, limit and dynamics

### 0.10 Cooling and heating rates

After the transition |D, n⟩ → |e, n − 1⟩, the atom evolves within the dressed states at the initial energy plus one motional quantum, E = Δ + ω_z, until it decays. After |D, n⟩ → |e, n + 1⟩, it does so at E = Δ − ω_z. To second order in the coupling H₁ of Eq. (0.21), the rates of the two processes are nA₋ and (n + 1)A₊, with [1, 2]

```math
A_\mp = \Gamma V^2\left|G_\Omega(\Delta \pm \omega_z)\right|^2 = \frac{(2\eta)^2\Omega_p^2\Omega_c^2}{4\Omega^2} \frac{\Gamma}{\left(\Delta \pm \omega_z \mp \Omega^2/4\omega_z\right)^2 + \Gamma^2/4}, \qquad (0.22)
```

where the probe contributes to the dressing through Ω² = Ω_c² + Ω_p² ([Appendix C](APPENDIX.md#c-the-cooling-and-heating-rates)). For a weak probe, Ω = Ω_c up to corrections of order (Ω_p/Ω_c)², and comparison with Eq. (0.13) gives

```math
A_\mp = (2\eta)^2 S(\pm\omega_z): \qquad (0.23)
```

the cooling and heating rates are the excitation spectrum of the atom at rest, scaled by the square of the effective Lamb–Dicke parameter and sampled at the red and blue motional sidebands (Fig. 0.5c). Because the dark state couples to the light only through the motion, the carrier does not contribute: an atom in |D, n⟩ scatters no photon without changing n. In a two-level atom, a photon absorbed on the carrier and emitted spontaneously changes n through the recoil ηu of the emitted photon, which adds to the heating a rate proportional to η²S(0) [2]. The exact zero of the Fano profile at δ = 0 removes this term, the recoil heating that limits Doppler cooling.

In the basis of the motional levels, the populations P_n obey the rate equation

```math
\dot P_n = A_-\left[(n + 1)P_{n+1} - nP_n\right] + A_+\left[nP_{n-1} - (n + 1)P_n\right], \qquad (0.24)
```

whose mean relaxes exponentially from any initial distribution,

```math
\langle n\rangle(t) = \langle n\rangle_\mathrm{ss} + \left(\langle n\rangle_0 - \langle n\rangle_\mathrm{ss}\right)e^{-Wt}, \qquad W = A_- - A_+, \qquad \langle n\rangle_\mathrm{ss} = \frac{A_+}{A_- - A_+}. \qquad (0.25)
```

**Discussion.** Equation (0.23) reduces EIT cooling to the shape of one spectrum: the cooling is fast where S(+ω_z) is large, and deep where S(−ω_z) is small. The Fano profile is the shape that makes both true at once, with its narrow peak at +ω_z and the wing of its zero at −ω_z.

### 0.11 Cooling condition and cooling limit

The cooling rate A₋ is largest when the narrow dressed state lies on the red sideband, δ₊ = ω_z, that is, by Eq. (0.10),

```math
\Omega^2 = 4\omega_z(\Delta + \omega_z). \qquad (0.26)
```

At this condition the denominator of A₋ reduces to Γ²/4, and that of A₊ to (2Δ)² + Γ²/4, so that the stationary occupation is

```math
\langle n\rangle_\mathrm{ss} = \left(\frac{\Gamma}{4\Delta}\right)^2 \qquad (0.27)
```

exactly. In the form of Eq. (0.16) the limit reads S(−ω_z)/S(+ω_z) = γ₊²/16ω_z²: the blue sideband lies 2ω_z below the narrow peak, in its Lorentzian wing, and the interference factor (δ/δ₊)² equals 1 at both sidebands. The two powers are conveniently expressed through the probe ratio Ω_p/Ω_c and the light-shift ratio Ω²/[4ω_z(Δ + ω_z)], which equals 1 at Eq. (0.26), where the light shift δ₊ of the narrow state equals ω_z. Away from this value the cooling rate falls on the scale of the narrow width and the stationary occupation rises steeply (Fig. 0.7a, b). At the cooling condition the cooling rate and the width of the narrow state are

```math
A_- = \frac{4V^2}{\Gamma} \simeq \frac{(2\eta)^2\Omega_p^2}{\Gamma}, \qquad \gamma_+ = \frac{\Gamma\omega_z}{\Delta + 2\omega_z}. \qquad (0.28)
```

The rates of Eq. (0.22) describe a weak excitation of the narrow resonance. An atom in |D, n⟩ is excited on the red sideband at the rate nA₋ into the narrow state, which consists mostly of |B⟩ ≃ |g₂⟩. A decay into |g₂⟩ leaves it there, and it returns to |D⟩ ≃ |g₁⟩ only through a decay into |g₁⟩, at the rate b₁γ₊. The excitation is weak when this return is faster than the excitation for every occupied level,

```math
n A_- \ll b_1\gamma_+. \qquad (0.29)
```

A stronger probe saturates the narrow resonance, and the cooling rate of the occupied levels no longer increases with Ω_p.

![Cooling and heating rates](images/fig7_rates.png)

*__Fig. 0.7. Cooling and heating rates.__ (a) The two rates, Eq. (0.22), and (b) the stationary occupation against Ω²/[4ω_z(Δ + ω_z)], which is 1 at the cooling condition, Eq. (0.26), at Δ/2π = <!--v:Delta-->250<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio-->0.015<!--/v-->. The dotted line is the limit (Γ/4Δ)². (c) At the cooling condition, against the detuning: the stationary occupation (Γ/4Δ)², Eq. (0.27), and the ratio γ₊/ω_z of the narrow width to the trap frequency, Eq. (0.28), which bounds the cooling rate through Eq. (0.29).*

**Discussion.** Equations (0.27) to (0.29) express the central trade-off of EIT cooling. A larger detuning lowers the stationary occupation as Δ⁻², because the blue sideband moves deeper into the wing of the Fano profile, but narrows the resonance as Δ⁻¹, which limits the cooling rate that Eq. (0.29) allows (Fig. 0.7c). For a finite cooling time the optimal detuning is therefore finite.

### 0.12 The closed forms at the lattice of this study

[Table 0.1](README.md) evaluates the closed forms for the lattice of this study ([chapter 1, Table 1.2](../01_three_level/README.md#parameters)) at a detuning close to the optimum found in chapter 1. At these settings the narrow resonance is resolved, γ₊/ω_z = <!--v:resolved-->0.023<!--/v-->, and the probe excites it on the red sideband at the rate (2η)²Ω_p²/Γ, nearly as efficiently as a resonant probe without the control, S(+ω_z)/S₀ = <!--v:red-->1.000<!--/v-->. On the blue sideband the excitation is suppressed to S(−ω_z)/S₀ = <!--v:blue-->3.31 × 10⁻⁵<!--/v-->. With the cooling rate A₋ = <!--v:A_minus-->3.58 × 10³<!--/v--> s⁻¹, Eq. (0.25) brings a thermal state at <!--v:T_axial-->30<!--/v--> µK to twice the stationary occupation <!--v:n_ss-->3.3 × 10⁻⁵<!--/v--> in <!--v:t_cool-->3.0<!--/v--> ms.

**Discussion.** The rates are those of a weak probe, Ω_p/Ω_c = <!--v:ratio-->0.015<!--/v-->: the probe sets the cooling rate, through S₀, and the control sets the position and the width of the narrow resonance, through Δ and Ω_c.

### 0.13 Cooling dynamics

The rate equation (0.24) maps a thermal distribution onto a thermal distribution: P_n remains geometric, P_n ∝ [⟨n⟩/(1 + ⟨n⟩)]ⁿ, with the mean of Eq. (0.25) (Fig. 0.8b). The time needed to approach the stationary occupation therefore grows only logarithmically with the initial occupation, by ln(⟨n⟩₀′/⟨n⟩₀)/W between two initial temperatures. At the settings of Table 0.1, the atoms at the hotter initial temperature of the study (⟨n⟩₀ = <!--v:nbar_hotter-->3.670<!--/v-->) reach the stationary occupation <!--v:delay-->0.23<!--/v--> ms later than those at the default one (⟨n⟩₀ = <!--v:nbar_default-->1.615<!--/v-->), and those at the colder one (⟨n⟩₀ = <!--v:nbar_colder-->0.617<!--/v-->) <!--v:advance-->0.27<!--/v--> ms earlier (Fig. 0.8a).

![Cooling dynamics from the three initial temperatures](images/fig8_dynamics.png)

*__Fig. 0.8. Cooling dynamics from the three initial temperatures.__ The rate equation (0.24) at the settings of Table 0.1. (a) ⟨n⟩ against time from the three initial temperatures of the study, radial/axial. (b) The populations P_n of the axial levels from the default initial temperature at 0, 0.3, 1, 3 and 10 ms. The distribution remains thermal while it cools.*

**Discussion.** This holds to second order in η and for a weak excitation. The master equation of chapter 1 adds the higher orders, which make the cooling rate of a level depend on n, and the saturation of the narrow resonance, Eq. (0.29). The distribution then no longer remains thermal, and a hotter initial temperature costs more than this logarithmic delay: at the settings of Table 0.1, the master equation gives ⟨n⟩ = <!--v:dir_counter-->1.2 × 10⁻⁴<!--/v--> after 10 ms (Fig. 0.6b), above the stationary <!--v:n_ss-->3.3 × 10⁻⁵<!--/v--> that the rate equation reaches within <!--v:t_cool-->3.0<!--/v--> ms.

### 0.14 Validity and outlook

The closed forms rest on seven approximations, and a later chapter removes or tests each of them:

* **The Lamb–Dicke regime**, second order in η: (2η)²(2⟨n⟩ + 1) ≪ 1, which is <!--v:ld-->0.20<!--/v--> for the thermal initial state of the harmonic oscillator. Chapter 1 uses the exact recoil operator.
* **A weak excitation of the narrow resonance**, Eq. (0.29): ⟨n⟩A₋/b₁γ₊ = <!--v:saturation-->0.53<!--/v--> for the initial state, with b₁ = <!--v:b1-->0.25<!--/v-->. Chapter 1 solves the master equation.
* **A harmonic axial motion**, with equally spaced levels: the level spacing of the lattice site decreases by E_r/h = <!--v:recoil-->2.03<!--/v--> kHz per quantum, against γ₊/2π = <!--v:width-->6.91<!--/v--> kHz. Chapter 2 uses the bound states of the site.
* **A closed Λ system**, in which |e⟩ decays only into |g₁⟩ and |g₂⟩: two thirds of the decays of |2′,0⟩ leave the clock pair ([Sect. 0.18](#018-leaks-out-of-the-clock-pair-and-repumpers)). Chapter 3 includes the sixteen sublevels of the D1 line, and chapters 6 and 7 their further dark states.
* **Two independent fields**, Ω_c and Ω_p set separately. Chapter 4 derives the tones from one laser and its modulators.
* **Levels without shifts**, no Zeeman and no Stark shifts. Chapter 5 adds the magnetic field and the lattice light.
* **A single motional degree of freedom at a fixed position**, atoms on the axis. Chapters 8 to 10 include the radial distribution of the atoms.

[Chapter 1](../01_three_level/README.md) solves the master equation, Eq. (0.18), with the exact recoil operator and a truncated but converged motional space. It determines where the closed forms hold and optimizes the settings for the occupation after a finite cooling time, not for the stationary limit. The next pages carry the theory to the real atom.

### References

1. G. Morigi, J. Eschner, and C. H. Keitel, Phys. Rev. Lett. **85**, 4458 (2000).
2. J. Eschner, G. Morigi, F. Schmidt-Kaler, and R. Blatt, J. Opt. Soc. Am. B **20**, 1003 (2003).

## The D1 line of ⁸⁷Rb

### 0.15 Hyperfine structure and Zeeman sublevels

The D1 line joins 5S₁/₂ and 5P₁/₂, both with the electronic angular momentum J = 1/2, and ⁸⁷Rb has the nuclear spin I = 3/2. In each level the hyperfine interaction couples J and I into the total angular momentum F = I ± 1/2, F = 1 and 2, each with 2F + 1 sublevels |F, m_F⟩, which a magnetic field B along the quantization axis splits. In the basis |m_J⟩|m_I⟩ the Hamiltonian of each level is

```math
H_L = \frac{\hbar\omega_\mathrm{hfs}}{2}\mathbf{I}\cdot\mathbf{J} + \mu_B B\left(g_J J_z + g_I I_z\right), \qquad (0.30)
```

with I and J in units of ħ, ω_hfs the hyperfine splitting of the level, ω_hfs/2π = <!--v:hfs_ground-->6.835<!--/v--> GHz in 5S₁/₂ and ω′_hfs/2π = <!--v:hfs-->816.66<!--/v--> MHz in 5P₁/₂ (ħω_hfs/2 is the hyperfine constant of a level with J = 1/2 and I = 3/2), μ_B the Bohr magneton, and g_J and g_I the electronic and nuclear g-factors [1]. A field along z conserves m_F = m_J + m_I, so that Eq. (0.30) splits into blocks of at most two states, and its eigenvalues are the formula of Breit and Rabi [2, 1] ([Appendix D](APPENDIX.md#d-the-breitrabi-formula-and-the-clock-field)),

```math
E(F = I \pm \tfrac{1}{2}, m_F) = -\frac{\hbar\omega_\mathrm{hfs}}{2(2I + 1)} + g_I\mu_B m_F B \pm \frac{\hbar\omega_\mathrm{hfs}}{2}\sqrt{1 + \frac{4m_F x}{2I + 1} + x^2}, \qquad x = \frac{(g_J - g_I)\mu_B B}{\hbar\omega_\mathrm{hfs}}. \qquad (0.31)
```

The shared code diagonalizes the same Hamiltonian with the Stark term of the lattice light ([`core/structure.py`](../core/structure.py)), and its energies agree with Eq. (0.31) without the lattice light to <!--v:br_dev-->2 × 10⁻⁶<!--/v--> Hz up to <!--v:B_max-->40<!--/v--> G ([validation](VALIDATION.md#the-sublevels-in-the-field)). For x ≪ 1, which holds up to tens of gauss in both levels, each sublevel moves linearly with the field,

```math
E(F, m_F) \simeq E_F + g_F\mu_B m_F B, \qquad g_{F = I \pm 1/2} = g_I \pm \frac{g_J - g_I}{2I + 1}, \qquad (0.32)
```

with g_F = <!--v:gF2-->+0.4998<!--/v--> for F = 2 and <!--v:gF1-->−0.5018<!--/v--> for F = 1 in 5S₁/₂, and <!--v:gF2e-->+0.1658<!--/v--> and <!--v:gF1e-->−0.1677<!--/v--> in 5P₁/₂. The ground sublevels move by about <!--v:zeeman_ground-->0.70<!--/v--> MHz/G per unit of m_F and those of 5P₁/₂ by about <!--v:zeeman_excited-->0.23<!--/v--> MHz/G, the two hyperfine levels of each in opposite directions (Fig. 0.9a, b).

![The sublevels of the D1 line in a magnetic field](images/fig9_zeeman.png)

*__Fig. 0.9. The sublevels of the D1 line in a magnetic field.__ From the diagonalization of Eq. (0.30), without the lattice light. (a, b) The Zeeman shifts of the sublevels of 5S₁/₂ and 5P₁/₂ against the field along the fiber, F = 2 solid and F = 1 dashed, with the clock pair and the second pair (Sect. 0.20) and their excited sublevels in color, from 0 to <!--v:B_max-->40<!--/v--> G. (c) The change of the frequency of the clock pair against the field, from the diagonalization at the depth of the lattice and from its expansion to second order, Eq. (0.33), with the clock field B₀ (dotted). (d) The sensitivity to the field of the two-photon frequency of the clock pair and of the second pair, Eq. (0.36), in Hz per mG.*

**Discussion.** The sublevels of F = 1 and F = 2 move in opposite directions because the electron spin points the other way relative to F in the two levels: g_F ≃ ±1/2. Every transition of the D1 line therefore moves with the field by an amount set by m_F and m_F′, and the selection rules of Sect. 0.17 decide which transitions each tone drives.

### 0.16 The clock pair and the clock field

The two sublevels |1,−1⟩ and |2,+1⟩ have g_F m_F ≃ +1/2 both, and move together to first order in B (Fig. 0.9a): their frequency difference, the frequency of the Raman transition that the probe and the control drive, depends on the field only through the small difference of their g-factors, 2g_I, and through the curvature of Eq. (0.31). Expanded to second order,

```math
\omega_\mathrm{clock}(B) \simeq \omega_\mathrm{hfs} + \frac{2g_I\mu_B B}{\hbar} + \frac{3}{8}\frac{(g_J - g_I)^2\mu_B^2B^2}{\hbar^2\omega_\mathrm{hfs}}, \qquad (0.33)
```

a linear term of <!--v:clock_linear-->−2.79<!--/v--> kHz/G and a quadratic one of <!--v:clock_quad-->431<!--/v--> Hz/G². The frequency is stationary at the clock field

```math
B_0 = -\frac{8}{3}\frac{g_I\hbar\omega_\mathrm{hfs}}{(g_J - g_I)^2\mu_B}, \qquad (0.34)
```

which gives B₀ = <!--v:clock_estimate-->3.229<!--/v--> G. The diagonalization at the depth of the lattice, which keeps every order in B, gives <!--v:clock_field-->3.229<!--/v--> G (Fig. 0.9c). There a field noise moves the two-photon resonance of the clock pair only at second order, which is why chapter 5 holds the field at B₀. At <!--v:hf_B_short-->30<!--/v--> G the clock pair moves by <!--v:clock_slope30-->23<!--/v--> Hz/mG, and near zero field by <!--v:clock_slope0-->2.8<!--/v--> Hz/mG (Fig. 0.9d).

**Discussion.** The clock pair gives the Λ system a two-photon resonance almost insensitive to the field at every field of this study, so that the narrow resonance stays where the control places it. Chapters 6 and 7 find that the best field is not B₀: the clock pair is insensitive enough everywhere, and the field is better used on the other sublevels ([Sect. 0.21](#021-the-optimum-near-zero-field)).

### 0.17 Light along the fiber and its selection rules

Inside a hollow-core fiber, light travels only along the fiber axis z, and the guided LP01 mode is close to a plane wave: its 1/e² radius w = <!--v:mode_um-->19<!--/v--> µm spans many wavelengths, so its polarization is transverse to z. The longitudinal field component is of order 1/(kw) ≈ <!--v:longitudinal-->7 × 10⁻³<!--/v--> of the transverse one and vanishes on the axis by symmetry. The magnetic field that sets the quantization axis is applied along the same axis, with coils coaxial with the fiber. A polarization transverse to the quantization axis has only σ⁺ and σ⁻ components, so every beam drives transitions with Δm_F = ±1 and none with Δm_F = 0 (π), and a circularly polarized beam drives σ⁺ or σ⁻ alone.

The probe is σ⁺ and drives |1, m⟩ → |F′, m + 1⟩, and the control is σ⁻ and drives |2, m⟩ → |F′, m − 1⟩. They meet at |2′,0⟩ from |1,−1⟩ and |2,+1⟩, the clock Λ system, with the line strengths <!--v:dip_probe-->1/12<!--/v--> on the probe leg and <!--v:dip_control-->1/4<!--/v--> on the control leg, in units of |⟨J = 1/2‖er‖J′ = 1/2⟩|². Each tone drives every other transition its polarization allows, to both excited hyperfine levels, each at its own detuning, which Fig. 3.1 and Table 3.2 of [chapter 3](../03_d1_manifold/README.md#model-and-parameters) list.

A field component B_t transverse to the fiber tilts the quantization axis by the angle θ_B = arctan(B_t/B) away from the beams. Along the field, each beam then acquires a π component of relative amplitude sin θ_B/√2 and a component of the opposite circular polarization of relative amplitude sin²(θ_B/2), which open transitions out of the dark state. Chapter 6 models a transverse field and computes the effect of field noise.

**Discussion.** The field along the fiber selects the clock Λ system: with pure σ⁺ and σ⁻ light, the probe and the control reach |2′,0⟩ only from |1,−1⟩ and |2,+1⟩. The same selection rules make them drive a second Λ system, one unit of m_F higher (Sect. 0.20).

### 0.18 Leaks out of the clock pair and repumpers

The excited state |2′,0⟩ decays to every ground sublevel it is coupled to by a dipole: to |1,−1⟩ with the branching ratio <!--v:br_1m1-->1/12<!--/v-->, to |2,+1⟩ with <!--v:br_2p1-->1/4<!--/v-->, and outside the clock pair to |1,0⟩ with <!--v:br_10-->1/3<!--/v-->, to |1,+1⟩ with <!--v:br_1p1-->1/12<!--/v--> and to |2,−1⟩ with <!--v:br_2m1-->1/4<!--/v-->. Two thirds of its decays leave the clock pair. The off-resonant excitation of the clock states by the other transitions of the tones adds further leaks, to every ground sublevel.

The tones themselves bring most of these atoms back. The control drives |2,−1⟩, |2,0⟩ and |2,+2⟩ to F′ = 2 at nearly its detuning Δ, and the probe drives |1,+1⟩ and |1,0⟩. No σ⁻ transition leaves |2,−2⟩: the F = 2 repumper, σ⁺ and tuned near the transitions from F = 2 to F′ = 1, empties it. The atoms that fall into |1,0⟩ meet the second Λ system of the probe and the control, |1,0⟩–|2′,+1⟩–|2,+2⟩, which can cool them where they are ([Sect. 0.20](#020-the-second-λ-system)). Chapters 3 and 4 add the repumping tones and every eliminated coupling, and [DESIGN.md](../DESIGN.md#sign-of-the-acousto-optic-frequency-shift) states which tone empties which sublevel at the optima.

**Discussion.** Every leak costs heating: each photon scattered outside the dark state kicks the atom, and an atom outside the clock pair is not cooled until it returns. A good configuration either returns the leaked atoms quickly or cools them where they land. The two optima of the field found in chapters 6 and 7 are these two strategies (Sects. 0.21 and 0.22).

### 0.19 The light shifts of the lattice

The <!--v:trap_nm-->1064<!--/v--> nm lattice light shifts the levels of the D1 line by their scalar polarizabilities, the ground level down by the depth U of the lattice and the excited level up [3, 4]:

```math
\Delta E(5S_{1/2}) = -U, \qquad \Delta E(5P_{1/2}) = +\frac{\left|\alpha(5P_{1/2})\right|}{\alpha(5S_{1/2})}U, \qquad (0.35)
```

with α the scalar polarizabilities at the wavelength of the lattice. At the antinode on the axis U/h = <!--v:U_ground-->11.19<!--/v--> MHz and the excited level moves up by <!--v:U_excited-->20.10<!--/v--> MHz, so that the D1 transition moves up by <!--v:U_D1-->31.29<!--/v--> MHz, equally for every pair of sublevels. Both levels have J = 1/2, so the electronic part of the polarizability has no tensor term, and the vector term vanishes for the linear polarization of the lattice. The ground hyperfine interval changes by <!--v:U_hfs-->−0.67<!--/v--> kHz through the small dependence of the polarizability on F, and a circular component A of the lattice polarization would split the ground sublevels as a field of A × <!--v:circ-->0.169<!--/v--> G along the fiber would ([chapter 5, Appendix A](../05_stark_zeeman/APPENDIX.md#a-hyperfine-zeeman-and-stark-terms)).

**Discussion.** The lattice light moves every transition of the D1 line by the same amount, which the detuning Δ, referred to the shifted transition, absorbs, and it leaves the two-photon resonances almost unchanged. The shared code diagonalizes the hyperfine, Zeeman and Stark terms together for every computation and every figure from chapter 5 on.

### References

1. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), available online at https://steck.us/alkalidata.
2. G. Breit and I. I. Rabi, Phys. Rev. **38**, 2082 (1931).
3. R. Grimm, M. Weidemüller, and Y. B. Ovchinnikov, Adv. At. Mol. Opt. Phys. **42**, 95 (2000).
4. F. Le Kien, P. Schneeweiss, and A. Rauschenbeutel, Eur. Phys. J. D **67**, 92 (2013).

## The magnetic field and its two optima

### 0.20 The second Λ system

The selection rules of Sect. 0.17 let the probe (σ⁺) and the control (σ⁻) join the ground sublevels |1, m⟩ and |2, m + 2⟩ through |F′, m + 1⟩ for every m that exists in both hyperfine levels: m = −1, the clock pair through |2′,0⟩, and m = 0, the pair |1,0⟩ and |2,+2⟩ through |2′,+1⟩. This second Λ system is the clock one translated by one unit of m_F, with other line strengths: <!--v:dip_probe2-->1/4<!--/v--> on its probe leg against <!--v:dip_probe-->1/12<!--/v-->, and <!--v:dip_control2-->1/6<!--/v--> on its control leg against <!--v:dip_control-->1/4<!--/v--> (Fig. 0.11). It has its own dark state, its own narrow resonance and its own Fano profile. Atoms reach it through the decays of Sect. 0.18: |2′,0⟩ decays into |1,0⟩ with the branching ratio <!--v:br_10-->1/3<!--/v-->.

The two systems never share a coherence. A product of two couplings of σ± light changes m_F by 0 or ±2, while the ground sublevels of the two systems differ in m_F by 1 or 3, so that no coherent process connects them, and an atom is in one system or the other ([chapter 6, Appendix A](../06_second_dark_state/APPENDIX.md#a-two-coherent-blocks)). An atom passes from one to the other only through a spontaneous emission, and the rates of the two systems add, weighted by their populations.

**Discussion.** Whether the second system cools or heats the atoms that fall into it depends on where its narrow resonance lies relative to the red sideband, which the magnetic field decides.

### 0.21 The optimum near zero field

The two-photon detuning of the second system differs from that of the clock pair by the difference of their two Raman frequencies,

```math
\delta_Z = \frac{\left[E(2,+2) - E(1,0)\right] - \left[E(2,+1) - E(1,-1)\right]}{\hbar} \simeq \frac{(g_J - g_I)\mu_B B}{2\hbar}, \qquad (0.36)
```

so that the probe reaches the two-photon resonance of the second system when its two-photon detuning on the clock pair is δ = δ_Z. By Eq. (0.32), δ_Z moves by (g_J − g_I)μ_B/2h = <!--v:dz_slope-->1.40<!--/v--> kHz per mG, while the clock pair moves by <!--v:clock_slope0-->2.8<!--/v--> Hz per mG near zero field (Fig. 0.9d).

Each system has its own narrow resonance, the light shift of Eq. (0.10) above its own dark resonance. The light shift grows with the square of the Rabi frequency of the control on that system, which is weaker on the second system, so that

```math
\delta_+^{(2)} = \frac{\sqrt{\Delta^2 + \Omega_2^2} - \Delta}{2} \simeq \frac{2}{3}\delta_+, \qquad \Omega_2^2 = \frac{2}{3}\Omega_c^2 + 3\Omega_p^2, \qquad (0.37)
```

with the factors 2/3 and 3 the ratios of the line strengths of the two systems. With the probe on the dark resonance of the clock pair, δ = 0, and its narrow resonance on the red sideband, δ₊ = ω_z, the clock pair cools as in Sect. 0.11. An atom in the second system has the two-photon detuning −δ_Z, and its red sideband samples its own spectrum at ω_z − δ_Z, which its narrow resonance reaches when

```math
\delta_Z = \omega_z - \delta_+^{(2)} \simeq \frac{\omega_z}{3}. \qquad (0.38)
```

At the settings of Table 0.1, δ₊⁽²⁾/2π = <!--v:narrow2-->201<!--/v--> kHz, and Eq. (0.38) asks for δ_Z/2π = <!--v:dz_need-->100<!--/v--> kHz, which the field B = <!--v:B_star-->+71 mG<!--/v--> gives: the narrow resonances of both systems then lie on the red sideband, and both systems cool (Fig. 0.10e). The searches of chapters 6 and 7 find <!--v:B6-->+52 mG<!--/v--> and <!--v:B7-->+59 mG<!--/v-->, close to this estimate. At the settings of their optima, the light shifts of Eq. (0.37), with the paths through F′ = 1 of Sect. 0.27 in chapter 7, place the narrow resonance of the clock pair <!--v:need6-->95<!--/v--> and <!--v:need7-->87<!--/v--> kHz farther from its dark resonance than that of the second system, so that the dark resonances of the two systems must lie as far apart. The field supplies δ_Z/2π = <!--v:dz6-->73<!--/v--> and <!--v:dz7-->82<!--/v--> kHz, and the light shifts of the four ground sublevels by the other tones supply the rest.

The second system pays for its cooling: only one system can have its dark resonance at the frequency of the probe. The second one lies δ_Z below its dark resonance, where its spectrum does not vanish, so that its atoms also scatter photons on the carrier, <!--v:S2_carrier-->1.5 × 10⁻⁵<!--/v--> of its own S₀ at the settings of Table 0.1, against none for the clock pair. Each of these photons heats through its recoil, and the optimum balances this heating against the cooling the second system gives ([chapter 6, Fano profile](../06_second_dark_state/README.md#the-two-λ-systems)).

**Discussion.** Near zero field the magnetic field is a fine tuning knob: it moves the dark resonance of the second system against that of the clock pair by <!--v:dz_slope-->1.40<!--/v--> kHz per mG, and an offset of about ω_z/3 puts both narrow resonances on the red sideband, so that the atoms that leak into |1,0⟩ are cooled where they land.

### 0.22 The sign of the field

The offset δ_Z must be positive. The narrow resonance of the second system lies closer to its dark resonance than that of the clock pair, by δ₊ − δ₊⁽²⁾ ≃ ω_z/3, and the field must raise the dark resonance of the second system by as much, which only B > 0 does, with δ_Z ∝ B (Fig. 0.10e). With B < 0 the narrow resonance of the second system moves toward the carrier and the blue sideband, where its atoms heat. With the four tones held at their frequencies at the optimum of chapter 7, reversing the field raises ⟨n⟩ after 10 ms from <!--v:n_forward-->5.2 × 10⁻³<!--/v--> to <!--v:n_reversed-->2.9 × 10⁻²<!--/v-->.

The sign is relative to the helicities of the beams. Reversing the field is equivalent to exchanging σ⁺ and σ⁻ between the two beams, because the energy of |F, m_F⟩ in the field −B equals that of |F, −m_F⟩ in the field B. The clock pair is the same for both signs, to the nuclear term of Eq. (0.33), but the second system moves to the other side of it ([DESIGN.md](../DESIGN.md#sign-of-the-field)).

**Discussion.** An experiment must calibrate the sign of the field together with the helicities of the beams. Scanning the field through zero, with the cooling as the signal, shows the two signs as two different values of ⟨n⟩ (Fig. 7.7a of [chapter 7](../07_f1_interference/README.md#magnetic-field)).

### 0.23 The optimum at high field

The searches of chapters 6 and 7 that start at the clock field, 3.23 G, end at <!--v:hf_B-->+30.0 G<!--/v-->, a field five hundred times larger than that of the optimum near zero field, with ⟨n⟩ after 10 ms only <!--v:high_factor-->1.58<!--/v--> times higher. Fig. 0.10a shows that these are two separate minima of the same landscape. With the settings of either optimum held and only the field changed, ⟨n⟩ after 10 ms has a minimum near 60 mG and another near 30 G, and between them it is about <!--v:sw_mid_factor-->30<!--/v--> times higher at 1 G. The two minima are two ways of dealing with the atoms that leave the clock pair (Fig. 0.10b).

**The atoms that leave the clock pair.** Every photon scattered from the clock pair, on the red sideband or on the carrier, leaves the atom in |2′,0⟩, which decays outside the clock pair two times in three: into |1,0⟩ with the branching ratio <!--v:br_10-->1/3<!--/v-->, into |2,−1⟩ with <!--v:br_2m1-->1/4<!--/v--> and into |1,+1⟩ with <!--v:br_1p1-->1/12<!--/v--> (Sect. 0.18). Each quantum removed costs at least one such photon, so that the atoms leave the clock pair repeatedly while they are cooled from ⟨n⟩ = <!--v:nbar7-->1.68<!--/v--> at 200/30 µK in chapter 7. Outside the clock pair it is not cooled, and the photons that bring it back heat it. A configuration of the field cools well if these atoms are either cooled where they land or brought back fast. The control, the strong tone, empties |2,−1⟩ at <!--v:ex21_1G-->1.9 × 10⁵<!--/v--> s⁻¹ at 1 G, within microseconds at any field. The atoms in |1,0⟩ and |1,+1⟩, five twelfths of the decays, are emptied only by the weak probe, at rates that the field sets (Fig. 0.10d).

**Three regimes of the field.** The two optima have nearly the same detuning and Rabi frequencies, so that the rates of Fig. 0.10d, computed at the optimum at high field, hold for both:

* **Below about 0.1 G**, |1,0⟩ is the ground state of the second Λ system near its two-photon resonance, and nearly dark: the probe empties it at only <!--v:ex10_1mG-->1.6 × 10⁻¹<!--/v--> s⁻¹ at 1 mG. The atoms that land there stay, <!--v:p10_1mG-->39<!--/v--> percent of them after 10 ms at 1 mG. Near <!--v:B7-->+59 mG<!--/v-->, where the narrow resonance of the second system lies on the red sideband, they are cooled where they stay (Sect. 0.21). This is the optimum near zero field.
* **From about 0.1 G to a few gauss**, δ_Z exceeds the trap frequency and the width of the narrow resonance, so that the second system no longer cools. The probe, about Δ from the transitions out of |1,0⟩ and |1,+1⟩, empties them at <!--v:ex10_1G-->3.1 × 10³<!--/v--> and <!--v:ex11_1G-->8.7 × 10³<!--/v--> s⁻¹ at 1 G. Each atom that lands in |1,0⟩ waits there <!--v:wait10_1G-->0.3<!--/v--> ms on average, uncooled, and the second system now lies below its dark resonance at both motional sidebands, where its spectrum excites the blue sideband, farther from the dark resonance, more than the red one. After 10 ms at 1 G, <!--v:p10_1G-->8.3<!--/v--> percent of the atoms are in |1,0⟩ and <!--v:p11_1G-->3.4<!--/v--> percent in |1,+1⟩, and ⟨n⟩ is largest near <!--v:n_peak_B-->0.5<!--/v--> G, <!--v:n_peak-->3.3 × 10⁻¹<!--/v--> with the settings of the optimum at high field.
* **Near μ_B B = ħΔ**, the Zeeman shifts bring the probe within about Δ/3 of both transitions while it stays Δ from that of the clock pair, as the next paragraphs derive. At <!--v:hf_B-->+30.0 G<!--/v--> it empties |1,0⟩ and |1,+1⟩ at <!--v:ex10_hf-->3.1 × 10⁴<!--/v--> and <!--v:ex11_hf-->7.8 × 10⁴<!--/v--> s⁻¹, <!--v:ex10_gain-->10<!--/v--> and <!--v:ex11_gain-->9<!--/v--> times faster than at 1 G. The cooling light itself returns the leaked atoms to the clock pair, while the dark state keeps the detuning that sets its narrow resonance: after 10 ms, <!--v:p10_hf-->0.38<!--/v--> percent of the atoms are in |1,0⟩ and <!--v:p11_hf-->0.15<!--/v--> percent in |1,+1⟩.

The optimum near zero field cools the leaked atoms where they land, and the optimum at high field brings them back fast. The fields in between do neither.

**The detunings at high field.** The Zeeman shifts separate the transitions out of different sublevels by tens of megahertz. With the probe and the control held at the detuning Δ from the transitions of the clock pair, their detunings from the transitions out of the other sublevels change, to first order in B, as

```math
D_\mathrm{probe}(|1, m\rangle \to |2', m + 1\rangle) \simeq \Delta - \frac{2}{3}(m + 1)\frac{\mu_B B}{\hbar}, \qquad D_\mathrm{control}(|2, m\rangle \to |2', m - 1\rangle) \simeq \Delta - \frac{1}{3}(1 - m)\frac{\mu_B B}{\hbar}, \qquad (0.39)
```

from g_F = −1/2, +1/2 and +1/6 for F = 1, F = 2 and F′ = 2 (Fig. 0.10f). For B > 0 the probe approaches the transitions out of |1,0⟩ and |1,+1⟩, and the control those out of |2,−1⟩ and |2,0⟩, the sublevels into which |2′,0⟩ decays (Sect. 0.18), while both tones stay Δ from the transitions of the clock pair. At the field

```math
\mu_B B = \hbar\Delta, \qquad (0.40)
```

the probe lies midway between its two transitions, Δ/3 above the one out of |1,0⟩ and Δ/3 below the one out of |1,+1⟩, and the control lies Δ/3 and 2Δ/3 above those out of |2,−1⟩ and |2,0⟩. For equal Rabi frequencies, a tone scatters an atom at the detuning Δ/3 about (Δ/D)² = 9 times faster than at Δ, so that the tones empty the leak sublevels within a few to tens of microseconds, while the dark state keeps the detuning that sets its narrow resonance. The second system lies δ_Z ≃ Δ from its two-photon resonance and no longer cools: its atoms are pumped out of it.

At the optimum at high field of chapter 7, Δ/2π = <!--v:hf_Delta-->42.7<!--/v--> MHz, and Eq. (0.40) gives B = <!--v:hf_estimate-->30.5<!--/v--> G, against the <!--v:hf_B-->+30.0 G<!--/v--> that the searches of chapters 6 and 7 find. There the probe lies <!--v:hf_p0-->+14.6<!--/v--> MHz from |1,0⟩ → |2′,+1⟩ and <!--v:hf_p1-->−13.2<!--/v--> MHz from |1,+1⟩ → |2′,+2⟩, and the control <!--v:hf_c1-->+14.8<!--/v--> MHz from |2,−1⟩ → |2′,−2⟩ and <!--v:hf_c0-->+28.8<!--/v--> MHz from |2,0⟩ → |2′,−1⟩, from the diagonalization at the depth of the lattice. ⟨n⟩ after 10 ms is <!--v:high_n-->8.2 × 10⁻³<!--/v-->, <!--v:high_factor-->1.58<!--/v--> times that of the optimum near zero field.

**Why the minimum lies near μ_B B = ħΔ.** The two exits are fastest at different fields. The probe reaches the transition out of |1,+1⟩ at μ_B B = 3ħΔ/4, Eq. (0.39), and that out of |1,0⟩ only at μ_B B = 3ħΔ/2, so that beyond μ_B B ≈ ħΔ the exit from |1,+1⟩ slows again while that from |1,0⟩ still speeds up (Fig. 0.10d). In the full model the two sublevels together hold the fewest atoms after 10 ms, <!--v:leak_min-->0.53<!--/v--> percent, at <!--v:leak_min_B-->31<!--/v--> G, and ⟨n⟩ after 10 ms is lowest at <!--v:n_min_B-->30<!--/v--> G (Fig. 0.10a, b). At <!--v:B_last-->50<!--/v--> G, |1,+1⟩ holds <!--v:p11_50-->2.1<!--/v--> percent of the atoms and ⟨n⟩ is <!--v:n_50-->3.0 × 10⁻²<!--/v-->, <!--v:f_50-->3.7<!--/v--> times its minimum. Eq. (0.40) is the field at which the probe lies Δ/3 from both transitions, the field that balances the two exits.

**Why it is robust, and what it costs.** At high field no narrow resonance has to be placed by the field. The field sets detunings of tens of megahertz from the leak transitions, so that ⟨n⟩ after 10 ms rises by 10 percent only when the field moves by <!--v:hf_axial10-->0.6<!--/v--> G, <!--v:hf_rel10-->2<!--/v--> percent of the field, whereas near zero field about <!--v:field_scale-->19<!--/v--> mG move the narrow resonance of the second system off the red sideband (Sect. 0.24). The price is that the leaked atoms are only brought back, and no longer cooled where they land.

The sign of the field matters here as well. Reversed, B < 0, Eq. (0.39) moves the tones away from the leak transitions, to Δ + 2Δ/3 and beyond, and at <!--v:hf_rev_B-->−30.0 G<!--/v-->, with the settings referred to the shifted transitions, ⟨n⟩ after 10 ms is <!--v:hf_rev_n-->0.90<!--/v-->.

![The two Λ systems and the leak transitions against the field](images/fig10_field.png)

*__Fig. 0.10. The magnetic field and its two optima.__ (a) ⟨n⟩ after 10 ms of chapter 7 against the field along the fiber, with the settings of its optimum near zero field (solid) and of its optimum at high field (dashed) held, referred to the transitions shifted at each field, and the two optima (stars). (b) Where the atoms are after 10 ms with the settings of the optimum at high field, on a logarithmic scale: the population outside the clock pair, and those of |1,0⟩, of |1,+1⟩ and of the other F = 2 sublevels. (c) The offset δ_Z/2π of the two-photon resonance of the second Λ system, Eq. (0.36), and the change of the two-photon frequency of the clock pair, with the two frequency scales that δ_Z reaches at the two optima, ω_z − δ₊⁽²⁾ at the settings of Table 0.1, Eq. (0.38), and the detuning Δ of the optimum at high field, Eq. (0.40) (dots), and the two optima of chapter 7 (stars). (d) The closed forms of the rates at which the probe empties |1,0⟩ and |1,+1⟩ and the control empties |2,−1⟩, with the settings of the optimum at high field and the detunings of Eq. (0.39): the rate out of |1,0⟩ is the spectrum of the second Λ system at its two-photon detuning −δ_Z, Eq. (0.13), the others the scattering rates of a two-level atom, Eq. (0.3). (e) Near zero field, at the settings of Table 0.1: the dark resonance and the narrow peak of each system against the field, as probe offsets from the dark resonance of the clock pair, with the carrier and the two motional sidebands (gray) and the optima of chapters 6 and 7 (vertical lines). The narrow peak of the second system crosses the red sideband at <!--v:B_star-->+71 mG<!--/v--> (dot). (f) At the detuning of the optimum at high field, the detunings of the probe and the control from the transitions out of the sublevels outside the clock pair, against the field, from the diagonalization at the depth of the lattice. The probe on |1,0⟩ and the control on |2,−1⟩ coincide. The dotted lines mark Eq. (0.40) and the star the optimum.*

**Discussion.** At high field the field is no longer a fine knob: it moves the tones onto the transitions out of the leak sublevels, so that the cooling light itself repumps, and the second system is given up. The condition μ_B B ≈ ħΔ is that of Eq. (0.38) with ω_z/3 replaced by Δ: in both regimes the field matters when its Zeeman shifts reach one of the two frequency scales of the scheme (Fig. 0.10c). Chapters [6](../06_second_dark_state/README.md#the-optimum-at-high-field) and [7](../07_f1_interference/README.md#the-optimum-at-high-field) analyze this optimum as fully as the one near zero field, with its level scheme, the populations of the leak sublevels against time and its tolerances.

### 0.24 Two configurations, and a choice of engineering

The two optima ask different things of the field.

* **Near zero field**, at <!--v:B7-->+59 mG<!--/v--> in chapter 7, ⟨n⟩ after 10 ms is lowest, <!--v:low_n-->5.2 × 10⁻³<!--/v-->. δ_Z moves by <!--v:dz_slope-->1.40<!--/v--> kHz per mG against the width of the narrow resonance of the second system, γ₊⁽²⁾/2π = <!--v:width2_7-->26<!--/v--> kHz at the optimum of chapter 7, so that about <!--v:field_scale-->19<!--/v--> mG moves it off the red sideband. With the tones held at their frequencies, a quasi-static field noise of <!--v:noise_axial7-->25<!--/v--> mG rms along the fiber doubles ⟨n⟩, and one of <!--v:noise_iso7-->14<!--/v--> mG rms in each direction does too. A field across the fiber tilts the quantization axis by the ratio of the two fields, <!--v:tilt_low-->9.7<!--/v-->° for 10 mG across <!--v:B7-->+59 mG<!--/v-->, and gives each beam a π component.
* **At high field**, at <!--v:high_B-->+30.0 G<!--/v-->, ⟨n⟩ after 10 ms is <!--v:high_n-->8.2 × 10⁻³<!--/v-->, <!--v:high_factor-->1.58<!--/v--> times higher. A field noise of tens of milligauss is a relative change of 10⁻³: it moves the leak transitions by tens of kilohertz against detunings of tens of megahertz, moves the clock pair by <!--v:clock_slope30-->23<!--/v--> Hz per mG, and tilts the quantization axis by <!--v:tilt_high-->0.33<!--/v--> mrad for 10 mG across. With the tones held, ⟨n⟩ rises by 1 percent when the axial field moves by <!--v:hf_axial1-->0.2<!--/v--> G and by 10 percent at <!--v:hf_axial10-->0.6<!--/v--> G, <!--v:hf_rel10-->2<!--/v--> percent of the field, and a field of <!--v:hf_trans_B-->1<!--/v--> G across the axis changes it by <!--v:hf_trans-->−9<!--/v--> percent.

With the tones held, the optimum near zero field cools better below about <!--v:cross_axial-->17<!--/v--> mG rms of quasi-static field noise along the fiber, or <!--v:cross_iso-->12<!--/v--> mG rms in each direction, and the optimum at high field above. The choice is therefore one of engineering, set by the field the laboratory can hold: near zero field, coils that cancel the background field with a field sensor in a feedback loop, or a magnetic shield, to keep the field stable to a few milligauss in every direction. At high field, a field of tens of gauss along the fiber from a solenoid or a pair of coils, with a current stable to about a percent, switched on after the lattice is loaded, and with its field at the other parts of the apparatus accounted for ([DESIGN.md](../DESIGN.md#two-field-configurations)).

**Discussion.** The low field gives the lower ⟨n⟩ and asks for a quiet field. The high field gives up a factor of <!--v:high_factor-->1.58<!--/v--> and is robust. Both are optima of the same apparatus and the same four tones, which the searches reach from different starting fields.

### References

1. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), available online at https://steck.us/alkalidata.

## Four paths in two Λ systems

### 0.25 Two excited hyperfine levels, four paths

The probe and the control reach the excited sublevel of each Λ system in both excited hyperfine levels: the clock pair through |2′,0⟩ and |1′,0⟩, the second pair through |2′,+1⟩ and |1′,+1⟩, F′ = 1 lying ω′_hfs/2π = <!--v:hfs-->816.66<!--/v--> MHz below F′ = 2 (Fig. 0.11). The spectrum of the probe is the sum of four paths in two systems. The two paths of one system start and end in the same ground sublevels, so that their amplitudes add before the rate is taken, and they interfere. The two systems never interfere with each other (Sect. 0.20): their rates add, weighted by their populations. This is the 2 × 2 structure of the Fano figures of chapters 6 and 7.

The couplings of the paths through F′ = 1 are those through F′ = 2 times the ratios κ_c for the control and κ_p for the probe, which are ratios of dipole matrix elements of the diagonalization:

* the clock system: κ_c = <!--v:kc_clock-->−1<!--/v-->, κ_p = <!--v:kp_clock-->+1<!--/v-->,
* the second system: κ_c = <!--v:kc_second-->−√3<!--/v-->, κ_p = <!--v:kp_second-->+1/√3<!--/v-->.

The signs follow from the electron and the nucleus. In the basis |m_J′⟩|m_I⟩ of 5P₁/₂, |F′ = 2, 0⟩ and |F′ = 1, 0⟩ are the symmetric and the antisymmetric superposition of |+1/2, −1/2⟩ and |−1/2, +1/2⟩. A dipole transition changes m_J and leaves m_I unchanged, so that the σ⁺ probe takes |1,−1⟩ only to |+1/2, −1/2⟩ and the σ⁻ control takes |2,+1⟩ only to |−1/2, +1/2⟩. The probe therefore reaches the two excited hyperfine levels with the same sign, and the control with opposite signs: κ_cκ_p = −1, in both systems.

![The couplings of the two Λ systems](images/fig11_paths_scheme.png)

*__Fig. 0.11. The four paths of the probe and the control.__ The ground and excited sublevels of the clock (a) and the second (b) Λ system, with the couplings of the probe (dashed, along −z) and of the control (solid, along +z), labeled with their dipole matrix elements in units of ⟨J = 1/2‖er‖J′ = 1/2⟩ from the diagonalization at zero field, and the ratios κ_c and κ_p of the couplings through F′ = 1 to those through F′ = 2. The diagram shows the couplings and their signs. The energies of the sublevels are those of Fig. 3.1 of [chapter 3](../03_d1_manifold/README.md#model-and-parameters).*

**Discussion.** Without the excited hyperfine splitting, the probe and the control would excite two orthogonal states, |+1/2, −1/2⟩ and |−1/2, +1/2⟩, and they would form no Λ system at all. The interference of EIT on the D1 line exists because the control is detuned from F′ = 2 by Δ, much less than ω′_hfs, so that one excited hyperfine level dominates.

### 0.26 No exact dark state

A ground superposition c₁|g₁⟩ + c₂|g₂⟩ is dark only if it is dark on every excited state it reaches. By Eq. (0.5) on each path, Ω_p c₁ + Ω_c c₂ = 0 and κ_pΩ_p c₁ + κ_cΩ_c c₂ = 0, which a nonzero superposition satisfies only if

```math
\kappa_c = \kappa_p, \qquad (0.41)
```

the same ratio of probe to control coupling on both paths. On the D1 line κ_c = −κ_p in the clock system and κ_c = −3κ_p in the second, so that the superposition dark on the path through F′ = 2 is bright on the path through F′ = 1, where its two amplitudes add: for the clock system its excitation through |1′,0⟩ is twice the sum of the incoherent rates of its two components ([chapter 7, Appendix B](../07_f1_interference/APPENDIX.md#b-dark-state-on-f--1)). Neither system keeps an exact dark state.

The two paths also share the two-photon coupling between the ground states, the amplitude of the Raman transition |g₁⟩ → |g₂⟩, which is a sum over the excited states of Ω_pΩ_c/2D for each, with its signs. With κ_cκ_p = −1, the path through F′ = 1 lowers it by the fraction Δ/(Δ + ω′_hfs): <!--v:raman_cut0-->23<!--/v--> percent at the detuning of Table 0.1, and <!--v:raman_cut7-->5.3<!--/v--> percent at the optimum of chapter 7. For Δ ≫ ω′_hfs the two paths cancel and the Raman coupling vanishes.

**Discussion.** The path through F′ = 1 is not a small perturbation of the dark state that one can tune away: Eq. (0.41) fails for every setting. What the settings control is its size, through the ratio of the two detunings, Δ/(Δ + ω′_hfs), and this is a second reason, beside the cooling rate that Eq. (0.29) allows, for which the optima of the D1 line lie at Δ/2π of tens of megahertz.

### 0.27 The amplitude of two paths

With the two excited states eliminated, |δ| ≪ Δ, the amplitude of the probe of one system is ([Appendix E](APPENDIX.md#e-two-excited-states))

```math
A(\delta) = \chi_p + \frac{\chi_R^2}{\delta - \chi_c} = \chi_p\frac{\delta - \delta_0}{\delta - \chi_c}, \qquad \delta_0 = \chi_c - \frac{\chi_R^2}{\chi_p}, \qquad (0.42)
```

with

```math
\chi_p = \frac{\Omega_p^2}{4}\left(\Pi_2 + \kappa_p^2\Pi_1\right), \qquad \chi_c = \frac{\Omega_c^2}{4}\left(\Pi_2 + \kappa_c^2\Pi_1\right), \qquad \chi_R = \frac{\Omega_p\Omega_c}{4}\left(\Pi_2 + \kappa_c\kappa_p\Pi_1\right), \qquad \Pi_2 = \frac{1}{\Delta + i\Gamma/2}, \qquad \Pi_1 = \frac{1}{\Delta + \omega'_\mathrm{hfs} + i\Gamma/2}, \qquad (0.43)
```

where δ is the two-photon detuning of the system, Ω_c and Ω_p the Rabi frequencies on its path through F′ = 2, and Π₂ and Π₁ the propagators of the two excited states, eliminated. Each term has a meaning. χ_p is the complex light shift of |g₁⟩ by the probe, the background that the broad resonances give. χ_c is the complex light shift of |g₂⟩ by the control through both excited levels: its real part places the narrow resonance, and −2 Im χ_c = γ₊ is its width. χ_R is the two-photon coupling of the two paths with their signs. With one path, Π₁ = 0, Eq. (0.42) is the Fano profile of Sect. 0.6, and δ₀ = 0. With two,

```math
\delta_0 = \frac{\Omega_c^2}{4}\frac{(\kappa_c - \kappa_p)^2\Pi_2\Pi_1}{\Pi_2 + \kappa_p^2\Pi_1}, \qquad (0.44)
```

which vanishes only for κ_c = κ_p, Eq. (0.41). Equations (0.42) to (0.44) give each feature of the profile, here for Γ ≪ Δ and with κ_cκ_p = −1:

* **The minimum.** δ₀ is complex: A has its zero below the real axis, so that |A| has a minimum at Re δ₀, Ω_c²/(2Δ + ω′_hfs) for the clock system, but does not vanish there.
* **The narrow peak** lies at Re χ_c = (Ω_c²/4)[1/Δ + κ_c²/(Δ + ω′_hfs)]: the path through F′ = 1 adds its own light shift to that of Eq. (0.10). For the clock system it lies (Ω_c²/4Δ)ω′_hfs²/[(Δ + ω′_hfs)(2Δ + ω′_hfs)] above the minimum, less than the δ₊ of one path.
* **The width** is γ₊ = Γ(Ω_c²/4)[1/Δ² + κ_c²/(Δ + ω′_hfs)²]: the path through F′ = 1 adds its scattering.
* **The zeros of the two paths.** The amplitude of each path vanishes where the ground superposition is dark on that path: for the clock system at Ω_c²/2(Δ + ω′_hfs) for the path through F′ = 2 and at Ω_c²/2Δ for the path through F′ = 1, on the two sides of the narrow peak.

The height of the narrow peak, 4|χ_R|²/γ₊, is lower than the S₀ of one path, because the path through F′ = 1 lowers the two-photon coupling and widens the resonance:

```math
\frac{S_\mathrm{peak}}{S_0} = \frac{\omega_\mathrm{hfs}'^2}{(\Delta + \omega'_\mathrm{hfs})^2 + \kappa_c^2\Delta^2}. \qquad (0.45)
```

The depth of the minimum is set by the ratio of the natural width to the excited hyperfine splitting alone, whatever the detuning and the Rabi frequencies:

```math
\frac{2|A|_\mathrm{min}}{S_0} = \left(\frac{\Gamma}{2\omega'_\mathrm{hfs}}\right)^2(\kappa_c - \kappa_p)^2(1 + \kappa_p^2), \qquad (0.46)
```

that is 2(Γ/ω′_hfs)² = <!--v:depth_clock-->9.9 × 10⁻⁵<!--/v--> for the clock system and (16/9)(Γ/ω′_hfs)² = <!--v:depth_second-->8.8 × 10⁻⁵<!--/v--> for the second.

Figure 0.12 shows the two systems at the detuning and the probe ratio of Table 0.1. The control is lowered by the factor <!--v:path_scale-->0.900<!--/v--> to Ω_c/2π = <!--v:path_Oc-->15.63<!--/v--> MHz, so that the narrow peak of the clock system lies on the red sideband again: with the control of Table 0.1 the path through F′ = 1 adds <!--v:path_shift-->71<!--/v--> kHz to its light shift. The minimum of the clock system lies at <!--v:path_min-->185.5<!--/v--> kHz, against <!--v:path_min_cf-->185.6<!--/v--> kHz from Eq. (0.44), with the depth <!--v:path_depth-->9.9 × 10⁻⁵<!--/v-->, and its narrow peak is <!--v:path_height-->0.555<!--/v--> S₀ high, against <!--v:path_height_cf-->0.556<!--/v--> S₀ from Eq. (0.45). The paths vanish at <!--v:path_zero2-->114.5<!--/v--> and <!--v:path_zero1-->488.0<!--/v--> kHz. On the carrier the clock system scatters <!--v:path_carrier-->3.8 × 10⁻⁵<!--/v--> S₀, where one path scatters nothing.

![The two paths of each Λ system](images/fig12_paths.png)

*__Fig. 0.12. The two paths of each Λ system.__ At Δ/2π = <!--v:Delta-->250<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio-->0.015<!--/v-->, with the control lowered to Ω_c/2π = <!--v:path_Oc-->15.63<!--/v--> MHz and the offset δ_Z/2π = <!--v:path_dz-->24<!--/v--> kHz of the second system, which place both narrow peaks on the red sideband, against the offset ν of the probe from the dark resonance of the clock pair without the path through F′ = 1. (a, b) The modulus of the amplitude of each path, b_k[(ν − H)⁻¹b]_k of [`core/spectrum.py`](../core/spectrum.py), and of their sum, in units of S₀/2 of the probe of the clock system, and (c, d) their phases. (e) The excitation rate of each system with both paths, and with the same light without the path through F′ = 1 (dotted), in units of S₀ of the probe of the clock system.*

**Discussion.** The path through F′ = 1 moves every feature of the Fano profile [1], in ways that Eqs. (0.42) to (0.46) quantify: it lifts the zero to a finite minimum of universal depth, adds to the light shift and to the width of the narrow resonance, and lowers its height. All of these scale with Δ/(Δ + ω′_hfs), so that they are a few percent at the optima of chapter 7, and the settings must be found with the paths included, since the light shift through F′ = 1 alone moves the narrow peak by more than its width.

### 0.28 Reading the Fano figures of chapters 6 and 7

Figures 6.5 and 7.5 show the clock system, and Figs. 6.6 and 7.6 both systems, in the representation of Fig. 0.5: the modulus of each amplitude in units of S₀/2 and the phase of the response −A, against the offset ν of the probe from its frequency at the optimum. Their zero of ν is the probe at the optimum, so that the two-photon detuning of the clock pair is ν + δ_eff, with δ_eff the two-photon detuning between the light-shifted clock states at the optimum ([chapter 6, Fano profile](../06_second_dark_state/README.md#fano-profile-and-the-two-λ-systems) and [chapter 7, Fano profile](../07_f1_interference/README.md#fano-profile-and-the-two-λ-systems)). Read them in this order.

1. **The minimum of the sum is the dark state.** It lies where the moduli of the broad and the narrow amplitudes are equal and their phases differ by π. In chapter 6, with one path per system, it is the dark resonance of Sect. 0.6, at ν = −δ_eff = <!--v:min6-->+4.2<!--/v--> kHz for the clock system, and its small depth comes from the rate at which the other tones empty |2,+1⟩. In chapter 7 it is the zero δ₀ of Eq. (0.44) lifted off the real axis, at ν = Ω_c²/(2Δ + ω′_hfs) − δ_eff = <!--v:min7_a-->62<!--/v--> − <!--v:min7_b-->26<!--/v--> = <!--v:min7-->36<!--/v--> kHz, with the depth of Eq. (0.46). The minimum of the second system lies δ_Z higher.
2. **The zeros of single paths are not dark states.** In Fig. 7.6 the path through F′ = 2 alone (dashed) vanishes just below the minimum of the sum, and the path through F′ = 1 alone (dash-dotted) vanishes above the narrow peak, where the sum is large. Each marks the superposition dark on that path only.
3. **The narrow peak lies a light shift above the minimum.** The control sets the distance, the light shift of Eq. (0.10) with one path, <!--v:sep6-->297<!--/v--> kHz at the optimum of chapter 6, and the closed form of Sect. 0.27 with two, <!--v:sep7-->264<!--/v--> kHz at the optimum of chapter 7. The second system has its peak closer to its minimum, by the factor of Eq. (0.37), and the field offsets its minimum by δ_Z so that both peaks reach the red sideband (Sect. 0.21).
4. **The height and the width of the narrow peak.** With one path, the peak is S₀ high and γ₊ wide, Eq. (0.16), lowered and widened a little by the decay of |2,+1⟩ through the other tones. With two paths Eq. (0.45) gives <!--v:height7-->0.895<!--/v--> S₀ at the optimum of chapter 7, and the width of Sect. 0.27 gives <!--v:width7-->39.2<!--/v--> kHz. The second system, with its stronger probe leg, peaks about three times higher in units of S₀ of the clock probe.
5. **Why the peaks must sit on the red sideband.** The motion samples each spectrum at ν = +ω_z to cool and at −ω_z to heat, Eq. (0.23), and the carrier adds the recoil heating of Sect. 0.10 wherever the spectrum does not vanish there. A narrow peak on the red sideband makes A₋ as large as the probe allows, and leaves the blue sideband in the wing of the Fano profile. A peak off the red sideband by more than its half-width loses the cooling rate as a Lorentzian, Eq. (0.16), while the heating barely changes.
6. **The weighted rates.** Panels (e, f) of Figs. 6.6 and 7.6 weight the two spectra by the populations of the two systems: the clock system dominates the cooling, and the second system, off its own dark resonance on the carrier, dominates the scattering there.

**Discussion.** Each feature of the figures of chapters 6 and 7 has a closed form in this chapter: the minimum, its depth, the position, height and width of the narrow peak, and the zeros of the single paths. The full model of the chapters adds the light shifts and the scattering by the other tones, which move each feature by a few kilohertz, and computes the cooling that results.

### References

1. U. Fano, Phys. Rev. **124**, 1866 (1961).

[Chapter 1](../01_three_level/README.md) solves the master equation without expanding the recoil in η and optimizes the settings for ⟨n⟩ after 10 ms.

The derivations behind this chapter are in its [appendix](APPENDIX.md), and its numerical checks in its [validation](VALIDATION.md).
