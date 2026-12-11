# 28. Stretched states and swapped roles

[← All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [Planned chapters](README.md)

**The question.** Two variants with the field along the fiber remain. One is a stretched Λ system through |2′,+2⟩ with both beams σ⁺. The other is the clock scheme with the roles of the control and the probe swapped. Does either cool the cloud better than the clock scheme of Part IV once every setting is searched again?

**The physics.** Along the field, a σ⁺ probe and a σ⁺ control form a Λ system with an exact dark state, as in [Transverse stretched Λ system](27_transverse_stretched.md). The legs and their dipole factors are:

| Leg | Transition | Dipole factor |
| --- | --- | --- |
| σ⁺ probe, stretched system | |1,+1⟩ → |2′,+2⟩ | 1/2 |
| σ⁺ control, stretched system | |2,+1⟩ → |2′,+2⟩ | 1/6 |
| Strong control, clock scheme | |2,+1⟩ → |2′,0⟩ | 1/4 against 1/12 |

In the stretched system every sublevel is then pumped toward m = +2. The sublevel |2,+2⟩ has no σ⁺ transition on the D1 line. It collects the atoms and stops the cooling. Three remedies empty it: a third tone with a σ⁻ component, an elliptical backward beam or a tilt of the field ([Stretched states](../DESIGN.md#stretched-states)). The pair moves by 1.40 kHz/mG, like the second Λ system ([Sect. 0.21 of chapter 0](../00_theory/README.md#021-the-optimum-near-zero-field)). In the clock scheme the dark state of [Eq. (0.6)](../00_theory/README.md#04-dark-and-bright-states-and-the-interference-of-two-paths) lies mostly in |1,−1⟩. Swapped, the strong field needs three times the power for the same Rabi frequency. The dark state lies mostly in the F = 2 sublevel of the pair. With the present polarizations the strong field then comes from one of two sources. One is the backward beam, which returns at most half the power. The other is the forward carrier tuned to F = 1, which drives the mirror pair |1,+1⟩, |2,−1⟩ ([Which leg carries the strong field](../DESIGN.md#which-leg-carries-the-strong-field)).

**The plan.** From the model completed in Part IV, each variant is optimized with its own tones and settings. This is done for one atom on the axis and then for the cloud. The stretched system is computed in the three cases above. The swapped scheme keeps the modulators, with f_EOM and f_A searched in both signs. Each search reports ⟨n⟩ after 10 ms and 1 − P₀. It also reports the fraction of atoms lost, the population left in |2,+2⟩ and the tolerance to the field. For an atom at rest each dark state must stay dark without the other couplings. The swapped scheme reduced to three levels must reproduce the closed forms of [chapter 0](../00_theory/README.md#011-cooling-condition-and-cooling-limit) with the roles exchanged.

**What it will tell the experiment.** Whether the clock pair and the assignment of the strong field stand against the alternatives, each optimized in the same apparatus. Both variants need little new hardware. They need another wave plate in the retro-reflection, a third tone or other modulator frequencies. The test is ⟨n⟩ from the sideband asymmetry and the populations of the ground sublevels after the cooling.
