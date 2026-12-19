# 13. Optical pumping by a second tone on the EOM

[← All chapters](../README.md#chapters) · [Index](../INDEX.md) · [Planned chapters](README.md)

**Research objective.** At the optimum of chapter 7 the clock pair holds 83 percent of the atoms after 10 ms. Most of the others are in |1,0⟩, a ground sublevel of the second Λ system. This system gives 36 percent of the rate on the red sideband, 49 percent of that on the blue sideband and 86 percent of that on the carrier ([chapter 7](../07_f1_interference/README.md#the-two-paths-of-each-λ-system)). It also sets the tolerance of ⟨n⟩ to field noise ([chapter 7](../07_f1_interference/README.md#magnetic-field-robustness)). Every chapter also starts each atom in |1,−1⟩, while the atoms arrive spread over the ground sublevels. Can a second radio-frequency tone on the EOM pump the atoms into the clock pair during the cooling? How much does it lower ⟨n⟩ on the axis and in the cloud, and what do its recoil and its further lines cost? Does the pump widen this tolerance?

**Physical model.** The tones already pump ([Design choices](../DESIGN.md#sign-of-the-acousto-optic-frequency-shift)). The control empties |2,−1⟩, |2,0⟩ and |2,+2⟩. The probe empties |1,+1⟩ and the F = 2 repumper empties |2,−2⟩. No tone empties |1,0⟩, which the second Λ system cools where it is. A σ⁻ pump on F = 1 → F′ = 1 empties |1,0⟩ and |1,+1⟩. It leaves |1,−1⟩ dark, since F′ = 1 has no m′ = −2. The only σ⁻ transition of |1,−1⟩ leads to |2′,−2⟩ and lies 816.66 MHz further ([Sect. 0.17](../00_theory/d1_line.md#017-light-along-the-fiber-and-its-selection-rules)). The forward beam is σ⁻ already. A second tone of frequency f₂ and index β₂ on the EOM adds forward lines of amplitude J_n(β)J_m(β₂) at ν_L + n f_EOM + m f₂. The line of orders n = 0 and m = +1 lies f₂ above the control. Without the field and the light shifts it is resonant with F = 1 → F′ = 1 for

```math
f_2 = \frac{\omega_\mathrm{hfs} - \omega'_\mathrm{hfs} - \Delta}{2\pi}. \qquad (P1)
```

Its backward copy returns σ⁺ and shifted by f_A. It lies at least |f_A| from the transitions out of |1,−1⟩, which it excites off resonance. The other lines of the two tones add Raman pairs at the two-photon detunings of Eq. (P2) of [The other sidebands of the EOM](15_modulator_sidebands.md). Each pumping photon heats by its recoil, axially and radially ([chapter 10](../10_trajectories/README.md#quantum-jumps-recoil-and-survival)). A stronger pump empties |1,0⟩ sooner and scatters the dark state more through its forward line and its backward copy. A σ⁺ part of its polarization would excite |1,−1⟩ through |1′,0⟩ on resonance. Two times in three a photon that the clock pair scatters leaves the atom outside it ([Sect. 0.18](../00_theory/d1_line.md#018-leaks-out-of-the-clock-pair-and-repumpers)). A pump before the cooling alone therefore cannot hold the atoms in the clock pair.

**Numerical protocol.** Three stages follow the order of the models. Each compares a search with the second tone against the same search with its drive at zero, from one starting point.

| Stage | Model | Settings |
| --- | --- | --- |
| 1 | One atom on the fiber axis, as in [chapter 7](../07_f1_interference/README.md) | searched from the optimum of chapter 7 |
| 2 | Atoms at rest across the core, with the tones of [Two tones on the AOM](11_two_aom_tones.md) | searched from the optimum of that chapter |
| 3 | The radial orbits of [chapter 9](../09_radial_motion/README.md) and the trajectories of [chapter 10](../10_trajectories/README.md) | the two optima of stage 2 |

[Optics on the fiber axis](../docs/OPTICS.md) gives stage 1 with its control and its tolerances. Stage 3 starts both optima from the same initial atoms, with independent noise. The gain is the ratio of the two values of ⟨n⟩ after 10 ms, with its paired uncertainty. Each stage reports ⟨n⟩ after 10 ms, 1 − P₀ and the population of each ground sublevel. It also gives the share of ⟨n⟩ that each sublevel carries. Stage 3 adds the fraction of atoms lost and the radial energy that the pumping adds.

Started with equal populations over all eight ground sublevels, one atom on the axis at the optimum of chapter 7 ends with an ⟨n⟩ after 10 ms higher by 9 percent. The frozen cloud of chapter 8 changes by −1 percent ([Limitations](../docs/LIMITATIONS.md#initial-state-preparation)). Two such initial internal states join the start in |1,−1⟩. The first has equal populations over F = 2, as after a molasses with its repumper. The second has equal populations over all eight sublevels. Three sequences share the same 10 ms:

| Sequence | Content |
| --- | --- |
| 1 | The cooling tones alone. |
| 2 | A pumping stage before the cooling, with the frequencies of the EOM and the AOM switched between the two. |
| 3 | The second tone kept on during the cooling. |

Sequence 3 is repeated across the axial field up to the clock field of 3.23 G and with the quasi-static field noise of chapter 7. With the second drive at zero the code must reproduce the model it extends. The pumping of an atom at rest is compared with rate equations for the populations. The lines of both tones are added until ⟨n⟩ converges.

**Experimental decision.** Five options treat the atoms that leave the clock pair for |1,0⟩. The table gives the hardware of each and what limits it.

| Option | Hardware | Limit or cost |
| --- | --- | --- |
| The second Λ system near zero field, as at the optimum of chapter 7 | none | The atoms in \|1,0⟩ are cooled where they are, with the rates above. With the tones held, a quasi-static field noise of 25 mG rms along the fiber doubles ⟨n⟩ ([chapter 7](../07_f1_interference/README.md#magnetic-field-robustness)) |
| The high field of +30.0 G along the fiber | coils for the field | The probe returns these atoms to the clock pair. Without noise ⟨n⟩ after 10 ms is 1.58 times that near zero field ([Design choices](../DESIGN.md#two-field-configurations)). Above about 12 mG rms of noise in each direction it is the lower of the two ([Measurements](../docs/MEASUREMENT.md#low-field-and-high-field-operating-points)) |
| A pumping stage before the cooling | a switch of the frequencies of the EOM and the AOM within the sequence | The atoms that leak during the cooling reach \|1,0⟩ again |
| A second tone on the EOM during the cooling | a second synthesizer and a combiner on the EOM | Its lines are tied to those of the EOM. Each line of the first tone keeps J₀(β₂)² of its power. The backward copy and the mixed lines excite \|1,−1⟩ off resonance and add Raman pairs |
| A further laser on F = 1 → F′ = 1 | a laser locked to this transition and its path into the fiber | Its frequency and power are free of the EOM. It keeps the recoil, the excitation of \|1,−1⟩ through F′ = 2 and the need for a pure σ⁻ polarization |

The searches give the frequency and the strength of the pump that either source must reach. The test is the population of each ground sublevel after the cooling, with the second tone on and off. It uses microwave spectroscopy resolved in the field with a resonant removal of the F = 2 atoms. The sideband asymmetry gives ⟨n⟩ in both cases.
