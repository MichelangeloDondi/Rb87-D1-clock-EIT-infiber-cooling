# 14. Interference of the decay channels

[← All chapters](../../README.md#chapters) · [Index](../INDEX.md) · [Planned chapters](README.md)

**Research objective.** Every chapter adds the decays of |2′,m⟩ and |1′,m⟩ into the same ground sublevel as independent channels. With the cross terms of the decay restored, how do the leaks out of the clock pair, the scattering from the dark state and ⟨n⟩ change?

**Physical model.** In 5P₁/₂, |2′,0⟩ and |1′,0⟩ are the symmetric and the antisymmetric superposition of |m_J′ = +1/2, m_I = −1/2⟩ and |−1/2, +1/2⟩ ([Sect. T.25 of the theory](../../theory/four_paths.md#t25-two-excited-hyperfine-levels-four-paths)). A spontaneous photon changes m_J and leaves m_I unchanged. A superposition of the two excited levels then decays as the electron alone would, into ground sublevels of its own m_I. With one jump operator per polarization q of the emitted photon summed over both excited levels,

```math
L_q = \sum_{e}\sum_{g}\langle g|d_q|e\rangle |g\rangle\langle e|, \qquad \dot\rho = \Gamma\sum_q\left(L_q\rho L_q^\dagger - \frac{1}{2}\left\{L_q^\dagger L_q, \rho\right\}\right), \qquad (P1)
```

with d_q normalized so that each excited sublevel decays at the rate Γ. Each term carries the recoil of Eq. (T.18). The product L_qρL_q† holds the cross terms of |2′,m⟩ and |1′,m⟩, which [chapter 7](../../chapters/07_f1_interference/APPENDIX.md#a-two-excited-sublevels-per-block) omits. The levels lie 816.66 MHz apart, about 140 natural widths. The probe and the control hold their coherence static in the frame of the block, so these terms do not average out. Their weight is of the order of the admixture of F′ = 1, Δ/(Δ + ω′_hfs). This admixture lowers the Raman coupling by 5.3 percent at the optimum of chapter 7 ([Sect. T.26](../../theory/four_paths.md#t26-no-exact-dark-state)). The cross terms change the branching ratios of [Sect. T.18](../../theory/d1_line.md#t18-leaks-out-of-the-clock-pair-and-repumpers). With them the leaks change.

**Numerical protocol.** The base is [chapter 10](../../chapters/10_trajectories/README.md), in whose trajectories a decay becomes one jump per polarization and direction of the photon. The jump acts on both excited sublevels of a block at once. The search starts at the optimum of chapter 10 and moves only on differences larger than the statistical error. It reports ⟨n⟩ after 10 ms, 1 − P₀, the fraction of atoms lost and the population of each ground sublevel. In the basis |m_J⟩|m_I⟩ every jump must conserve m_I. Without the cross terms the code must reproduce chapter 10 trajectory by trajectory. For an atom at rest the trajectories are compared with the master equation of Eq. (P1).

**Experimental decision.** The branching decides where the atoms leak. It decides which repumping the tones must provide and how many atoms stay outside the clock pair, which holds 86 percent of them in chapter 10. The test is the population of each ground sublevel after the cooling, resolved by microwave spectroscopy in the field. It uses two detunings of the control, since the cross terms grow with Δ. The test needs no change of the apparatus. It fixes the leaks that the pump of [Optical pumping by a second tone on the EOM](../../chapters/13_second_drive/README.md) must empty.
