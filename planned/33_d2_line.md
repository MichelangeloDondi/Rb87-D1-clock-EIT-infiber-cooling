# 33. The D2 line of ⁸⁷Rb

[← All chapters](../README.md#chapters) · [Index](../INDEX.md) · [Planned chapters](README.md)

**Research objective.** Does the clock scheme of Part IV work on the D2 line of ⁸⁷Rb at 780 nm in the same fiber lattice? What does the structure of 5P₃/₂ change? Which of the two lines cools better?

**Physical model.** The excited level 5P₃/₂ has four hyperfine levels F′ = 0 to 3, between 72 and 267 MHz apart [1]. A Λ system detuned by tens of megahertz from one of them lies close to the others. Their paths leave no exact dark state ([Sect. 0.26](../00_theory/four_paths.md#026-no-exact-dark-state)). The transition F = 2 → F′ = 3 has no dark superposition, so light near it scatters from every atom in F = 2. The clock pair |1,−1⟩ and |2,+1⟩ stays the same. A σ⁺ probe and a σ⁻ control join it through |1′,0⟩ and |2′,0⟩. The probe also reaches |0′,0⟩, and the control |3′,0⟩. The level 5P₃/₂ has J = 3/2 and so a tensor polarizability, which 5P₁/₂ lacks. The shift of each of its sublevels by the lattice light then depends on |m′|. D2 has twice the line strength of D1 ([The D1 line](../DESIGN.md#transition)).

**Numerical protocol.** From the model of Part IV the excited manifold becomes 5P₃/₂, with its 16 sublevels and its atomic data [1]. The full diagonalization of the hyperfine, Zeeman and Stark terms is the same. It adds the tensor part of the light shift. The tones come from the same modulators, retuned. The scheme is optimized with its own settings, for one atom on the axis and then for the cloud from the default initial temperature. It is reported with ⟨n⟩ after 10 ms and 1 − P₀. The report also gives the fraction of atoms lost, the population outside the clock pair and the tolerance to the field. Without the lattice light the diagonalization must agree with the Breit–Rabi formula, [Eq. (0.31)](../00_theory/d1_line.md#015-hyperfine-structure-and-zeeman-sublevels). With the data of the D1 line the code must reproduce Part IV.

**Experimental decision.** Whether the D2 line cools better than the D1 line in the same fiber. The D2 line needs no new laser where the magneto-optical trap already runs on it. On each line the test with the same cloud is ⟨n⟩ from the sideband asymmetry and the population outside the clock pair.

## References

1. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), available online at https://steck.us/alkalidata.
