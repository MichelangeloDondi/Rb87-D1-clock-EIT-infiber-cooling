# Motivation and the two-level atom

<!-- begin nav -->
[← 0. EIT cooling theory](README.md) · [All chapters](../README.md#chapters) · [Index](../INDEX.md) · [Dark and dressed states of the Λ system →](dark_states.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [0.1 Motivation](#01-motivation) · [0.2 The driven two-level atom](#02-the-driven-two-level-atom) · [References](#references)
<!-- end contents -->

## 0.1 Motivation

An atom confined in a harmonic potential of frequency ω_z absorbs light on a carrier and on motional sidebands. The carrier leaves its motional state unchanged. The sidebands are displaced by multiples of ω_z and add or remove motional quanta. Resolved-sideband cooling drives the red sideband selectively and requires a transition narrower than the trap frequency [1, 2]. In the lattice of this study the natural linewidth of the D1 line of ⁸⁷Rb is Γ/2π = <!--v:Gamma-->5.75<!--/v--> MHz. It exceeds the axial trap frequency ω_z/2π = <!--v:omega_z-->301.24<!--/v--> kHz by a factor of <!--v:Gamma_over_wz-->19<!--/v-->, so the sidebands are not resolved. Cooling by electromagnetically induced transparency (EIT) creates a resolved resonance on this broad transition through the interference of two excitation paths [3–5]. It was first demonstrated with a trapped ion [6] and has since cooled long strings of ions [7]. With neutral atoms it has brought small ensembles in a standing-wave dipole trap to an axial ground-state population of 0.78 [8]. It has also cooled atoms in optical lattices [9].

The chapter builds the theory in six steps, for a reader who knows quantum mechanics and the two-level atom and has not met EIT. This section recalls the driven two-level atom (Sect. 0.2). Each section ends with a short discussion, and the [appendix](APPENDIX.md) derives what the sections state as results. The table lists the sections that follow Sect. 0.2. The last three carry the theory to ⁸⁷Rb.

| content | sections |
|---|---|
| The Λ system, with its dark and dressed states and its Fano profile | [Sects. 0.3 to 0.6](dark_states.md) |
| The coupling of the dark state to the motion | [Sects. 0.7 to 0.9](motion.md) |
| The cooling that the coupling produces | [Sects. 0.10 to 0.14](cooling_rates.md) |
| The sublevels of the D1 line of ⁸⁷Rb | [Sects. 0.15 to 0.19](d1_line.md) |
| The magnetic field and the second Λ system that the same light drives | [Sects. 0.20 to 0.24](magnetic_field.md) |
| The interference of the paths through the two excited hyperfine levels | [Sects. 0.25 to 0.28](four_paths.md) |

## 0.2 The driven two-level atom

A two-level atom has a ground state |g⟩ and an excited state |e⟩ separated by ħω₀. A laser field of frequency ω drives it. The field couples the two states through the electric dipole of the transition. The Rabi frequency Ω is the matrix element of the dipole along the polarization of the field times the field amplitude, divided by ħ. In the frame rotating at ω and without the terms that oscillate at 2ω (the rotating-wave approximation), the Hamiltonian is

```math
\frac{H}{\hbar} = D|g\rangle\langle g| + \frac{\Omega}{2}\left(|e\rangle\langle g| + |g\rangle\langle e|\right), \qquad (0.1)
```

with D = ω − ω₀ the detuning, positive above resonance (blue). In this frame |g⟩ together with one photon of the field lies ħD above |e⟩. The coupling mixes the two states ([Appendix A](APPENDIX.md#a-the-two-level-atom-in-the-rotating-frame)). Its eigenstates are the dressed states of the two-level atom. They have the energies

```math
E_\pm = \hbar\frac{D \pm \sqrt{D^2 + \Omega^2}}{2}. \qquad (0.2)
```

The coupling pushes the two levels apart, and at D = 0 they are split by ħΩ (Fig. 0.1a). Far from resonance, for |D| ≫ Ω the dressed state that continues |g⟩ is shifted by ħ(√(D² + Ω²) − |D|)/2 ≃ ħΩ²/4D. The shift is upward for a blue detuning and downward for a red one. This dressed state holds the excited-state population (Ω/2D)². The shift is the light shift, or AC Stark shift. The lattice light shifts every sublevel of the study in this way. Every off-resonant tone shifts the sublevels it couples.

The excited state decays at the rate Γ. The optical Bloch equations add this decay to Eq. (0.1). In their stationary state the atom scatters photons at the rate [10]

```math
\Gamma_\mathrm{sc} = \Gamma\rho_{ee} = \frac{\Gamma}{2}\frac{s}{1 + s}, \qquad s = \frac{2\Omega^2}{\Gamma^2 + 4D^2}, \qquad (0.3)
```

with ρ_ee the excited-state population and s the saturation parameter. For a weak drive (s ≪ 1) the scattering rate is the Lorentzian Γ(Ω/2)²/(D² + Γ²/4) of full width Γ. Its peak Ω²/Γ on resonance is the unit S₀ of the excitation spectra of this study. Far from resonance the rate falls as ΓΩ²/4D², faster than the light shift. The ratio of the two is |D|/Γ (Fig. 0.1b). A far-detuned drive therefore shifts the ground state by much more than it broadens it [11].

![The driven two-level atom](images/fig1_two_level.png)

*__Fig. 0.1. The driven two-level atom.__ (a) The energies of the dressed states against the detuning, Eq. (0.2). The Rabi frequency is Ω/2π = <!--v:Omega_c-->17.36<!--/v--> MHz, that of the control in Table 0.1. The uncoupled states |g⟩ and |e⟩ are dashed. (b) The light shift of the ground state is Eq. (0.2) and the scattering rate is Eq. (0.3), both against the detuning at the same Rabi frequency. Their far-detuned limits Ω²/4D and ΓΩ²/4D² are dotted. The vertical line marks the detuning of Table 0.1, D/2π = <!--v:Delta-->250<!--/v--> MHz. At this detuning the light shift is <!--v:tl_shift-->301.17<!--/v--> kHz, close to the axial trap frequency ω_z/2π (dashed). The scattering rate is Γ_sc/2π = <!--v:tl_rate-->6.92<!--/v--> kHz, close to the width γ₊/2π = <!--v:width-->6.91<!--/v--> kHz of the narrow resonance of Table 0.1 (dots).*

**Discussion.** A two-level atom offers either strong scattering near resonance or a light shift with little scattering far from it. Doppler cooling uses the first, and Γ sets its limit. A far-detuned drive dresses the ground state into a level whose shift and width are set by the drive. The width can be made much smaller than Γ (Fig. 0.1b). The table gives the shift and the width of this level.

| level | shift | width |
|---|---|---|
| the ground state dressed by a far-detuned drive | Ω²/4D | ΓΩ²/4D² |
| the same level at the settings of Table 0.1 | equal to the trap frequency | <!--v:tl_narrow-->44<!--/v--> times smaller than ω_z |

EIT cooling uses such a level as its narrow resonance. In the Λ system of the next section the control dresses one ground state in exactly this way. The interference of two excitation paths keeps the atom in a third state that is dark to the light. Only its motion can excite the atom from this state.

## References

1. D. Leibfried, R. Blatt, C. Monroe, and D. Wineland, Rev. Mod. Phys. **75**, 281 (2003).
2. J. Eschner, G. Morigi, F. Schmidt-Kaler, and R. Blatt, J. Opt. Soc. Am. B **20**, 1003 (2003).
3. G. Morigi, J. Eschner, and C. H. Keitel, Phys. Rev. Lett. **85**, 4458 (2000).
4. G. Morigi, Phys. Rev. A **67**, 033402 (2003).
5. M. Fleischhauer, A. Imamoglu, and J. P. Marangos, Rev. Mod. Phys. **77**, 633 (2005).
6. C. F. Roos, D. Leibfried, A. Mundt, F. Schmidt-Kaler, J. Eschner, and R. Blatt, Phys. Rev. Lett. **85**, 5547 (2000).
7. R. Lechner, C. Maier, C. Hempel, P. Jurcevic, B. P. Lanyon, T. Monz, M. Brownnutt, R. Blatt, and C. F. Roos, Phys. Rev. A **93**, 053401 (2016).
8. T. Kampschulte, W. Alt, S. Manz, M. Martinez-Dorantes, R. Reimann, S. Yoon, D. Meschede, M. Bienert, and G. Morigi, Phys. Rev. A **89**, 033404 (2014).
9. E. Haller, J. Hudson, A. Kelly, D. A. Cotta, B. Peaudecerf, G. D. Bruce, and S. Kuhr, Nat. Phys. **11**, 738 (2015).
10. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), available online at https://steck.us/alkalidata.
11. R. Grimm, M. Weidemüller, and Y. B. Ovchinnikov, Adv. At. Mol. Opt. Phys. **42**, 95 (2000).
