# 14. Optical pumping with the cooling

[← All chapters](../README.md#cooling-models-and-numerical-results) · [Index](../INDEX.md) · [Planned chapters](README.md)

**Research objective.** Every chapter starts each atom in |1,−1⟩, as after a complete optical pumping, while the atoms arrive spread over the ground sublevels. Do the cooling tones pump them into the clock pair fast enough? Or does the sequence need pumping light of its own, at a cost in time and in ⟨n⟩? Does a pump kept on during the cooling also lower ⟨n⟩ itself?

**Physical model.** The tones already pump. The control empties |2,−1⟩, |2,0⟩ and |2,+2⟩. The probe empties |1,+1⟩. The F = 2 repumper empties |2,−2⟩. The second Λ system cools the atoms in |1,0⟩ where they are ([Sect. 0.18 of chapter 0](../00_theory/README.md#018-leaks-out-of-the-clock-pair-and-repumpers), [Design choices](../DESIGN.md#sign-of-the-acousto-optic-frequency-shift)). Started with equal populations over all eight ground sublevels, one atom on the axis at the optimum of chapter 7 ends with an ⟨n⟩ after 10 ms higher by 9 percent. The frozen cloud of chapter 8 changes by −1 percent ([Known limitations](../docs/LIMITATIONS.md#initial-state-preparation)). A dedicated tone has a natural target. Under σ⁻ light on F = 1 → F′ = 1, |1,−1⟩ has no partner, since F′ = 1 has no m′ = −2. Its only σ⁻ transition, to |2′,−2⟩, lies 816.66 MHz away ([Sect. 0.17](../00_theory/README.md#017-light-along-the-fiber-and-its-selection-rules)). The forward beam is σ⁻ already. However, f_EOM ties the frequency of its F = 1 repumper to that of the probe. Each pumping photon heats by its recoil, axially and radially ([chapter 10](../10_trajectories/README.md#quantum-jumps-recoil-and-survival)).

**Numerical protocol.** The base is chapter 10, with the atoms started without coherence. Two starts are compared. The first has equal populations over F = 2, as assumed after a molasses with its repumper. The second has equal populations over all eight sublevels. Three sequences share the same 10 ms:

| Sequence | Content |
| --- | --- |
| 1 | The cooling tones alone. |
| 2 | A pumping stage before the cooling, with the frequencies of the EOM and the AOM switched between the two. |
| 3 | A pumping tone kept on during the cooling. |

The durations and settings of both stages are searched together from the optimum of chapter 10. Each sequence reports ⟨n⟩ after 10 ms and 1 − P₀. It also reports the fraction in the clock pair, the fraction of atoms lost and the radial energy that the pumping adds. It splits ⟨n⟩ into the shares of the ground sublevels. The populations alone do not identify the dark state, which also needs the coherence between the two states of the clock pair. The chapter asks whether a pump shortens the time that the atoms spend outside the dark state. Sequence 3 is repeated across the axial field up to the clock field of 3.23 G. The chapter also tests whether a second radio-frequency tone on the EOM can supply the pump without a further laser. The planned chapter on the [other sidebands of the EOM](15_modulator_sidebands.md) checks the sidebands of the two tones. Started in |1,−1⟩ without pumping, the code must reproduce chapter 10. The pumping of an atom at rest is compared with rate equations for the populations.

**Experimental decision.** Whether the sequence needs a pumping stage, and its duration and frequencies. The test is the population of each ground sublevel before and after the cooling. It uses microwave spectroscopy resolved in the field with a resonant removal of the F = 2 atoms. It also reads ⟨n⟩ from the sideband asymmetry. A pumping stage costs a switch of the frequencies of the EOM and the AOM within the sequence.
