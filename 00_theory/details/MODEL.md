# 0. EIT cooling theory: motivation and the two-level atom

<!-- begin nav -->
[0. EIT cooling theory](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [1. Three-level model →](../../01_three_level/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [0.1 Motivation](#01-motivation) · [0.2 The driven two-level atom](#02-the-driven-two-level-atom) · [References](#references)
<!-- end contents -->

## 0.1 Motivation

An atom confined in a harmonic potential of frequency ω_z absorbs light on a carrier, which leaves its motional state unchanged, and on motional sidebands displaced by multiples of ω_z, which add or remove motional quanta. Resolved-sideband cooling drives the red sideband selectively and requires a transition narrower than the trap frequency [1, 2]. For the D1 line of ⁸⁷Rb in the lattice of this study, the natural linewidth Γ/2π = <!--v:Gamma-->5.75<!--/v--> MHz exceeds the axial trap frequency ω_z/2π = <!--v:omega_z-->301.24<!--/v--> kHz by a factor of <!--v:Gamma_over_wz-->19<!--/v-->, so the sidebands are not resolved. Cooling by electromagnetically induced transparency (EIT) creates a resolved resonance on this broad transition through the interference of two excitation paths [3, 4, 5]. It was first demonstrated with a trapped ion [6] and has since cooled long strings of ions [7] and neutral atoms in an optical lattice [8].

The chapter builds the theory in six steps, for a reader who knows quantum mechanics and the two-level atom and has not met EIT. This page recalls the driven two-level atom (Sect. 0.2). The Λ system follows, with its dark and dressed states and its Fano profile ([Sects. 0.3 to 0.6](DRESSED_STATES.md)), then the coupling of the dark state to the motion ([Sects. 0.7 to 0.9](MOTION.md)) and the cooling it produces ([Sects. 0.10 to 0.14](RATES.md)). The last three steps carry the theory to ⁸⁷Rb: the sublevels of its D1 line ([Sects. 0.15 to 0.19](SUBLEVELS.md)), the magnetic field and the second Λ system that the same light drives ([Sects. 0.20 to 0.24](TWO_FIELD_OPTIMA.md)), and the interference of the paths through the two excited hyperfine levels ([Sects. 0.25 to 0.28](TWO_PATHS.md)). Each section ends with a short discussion, and the [appendix](APPENDIX.md) derives what the sections state as results.

## 0.2 The driven two-level atom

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

![The driven two-level atom](../images/fig1_two_level.png)

*__Fig. 0.1. The driven two-level atom.__ (a) The energies of the dressed states, Eq. (0.2), against the detuning, for the Rabi frequency Ω/2π = <!--v:Omega_c-->17.36<!--/v--> MHz of the control in Table 0.1, with the uncoupled states |g⟩ and |e⟩ (dashed). (b) At the same Rabi frequency, the light shift of the ground state, Eq. (0.2), and the scattering rate, Eq. (0.3), against the detuning, with their far-detuned limits Ω²/4D and ΓΩ²/4D² (dotted). At D/2π = <!--v:Delta-->250<!--/v--> MHz, the detuning of Table 0.1 (vertical line), the light shift is <!--v:tl_shift-->301.17<!--/v--> kHz, close to the axial trap frequency ω_z/2π (dashed), and the scattering rate is Γ_sc/2π = <!--v:tl_rate-->6.92<!--/v--> kHz, close to the width γ₊/2π = <!--v:width-->6.91<!--/v--> kHz of the narrow resonance of Table 0.1 (dots).*

**Discussion.** A two-level atom offers either strong scattering, near resonance, or a light shift with little scattering, far from it. Doppler cooling uses the first, and Γ sets its limit. The ground state dressed by a far-detuned drive is a level whose shift, Ω²/4D, and width, ΓΩ²/4D², are set by the drive, and whose width can be made much smaller than Γ. At the settings of Table 0.1 its shift equals the trap frequency, and its width is <!--v:tl_narrow-->44<!--/v--> times smaller than ω_z (Fig. 0.1b). EIT cooling uses such a level as its narrow resonance: in the Λ system of the next page the control dresses one ground state in exactly this way, and the interference of two excitation paths keeps the atom in a third state, dark to the light, from which only its motion can excite it.

## References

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
