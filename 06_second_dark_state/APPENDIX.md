# Appendix 6. Second dark resonance

## A. Two coherent blocks

The model is that of chapter 5, with two coherent blocks in place of one ([`core/d1.py`](../core/d1.py), `SECOND_BLOCK`). The clock block holds |1,−1⟩, |2,+1⟩ and |2′,0⟩, and the second holds |1,0⟩, |2,+2⟩ and |2′,+1⟩; in each, the probe drives the transition from F = 1 and the control that from F = 2, with the dipole matrix elements and the energies of the diagonalization of chapter 5, Appendix A. Each block is written in its own rotating frame, in which the probe and the control are time independent, and each carries the axial motion as in chapter 2. All the other couplings of the four tones are eliminated as in chapter 3, Appendix C.

The density matrix has no coherence between the two blocks. The tones propagate along the fiber axis and are σ⁺ or σ⁻, so that a product of two couplings changes m_F by 0 or ±2; the ground sublevels of the two blocks differ in m_F by 1 (|1,−1⟩ and |1,0⟩, |2,+1⟩ and |2,+2⟩) or by 3 (|1,−1⟩ and |2,+2⟩), and their excited sublevels by 1. No coherent coupling connects them, and spontaneous decay feeds a ground coherence only from a coherence between excited sublevels, of which each block has one and none with the other; the block-diagonal form is therefore exact within the model.

## B. Magnetic field as a setting

In a field B along the axis, the two-photon resonance of the second pair is displaced from that of the clock pair by

```math
\big[E(2,+2) - E(1,0)\big] - \big[E(2,+1) - E(1,-1)\big] = (g_2 - g_1) \mu_B B + O(B^2) \approx h \times 1.40\ \mathrm{MHz/G} \times B, \qquad (A1)
```

with g₂ = −g₁ ≈ 1/2 the Landé factors of the two ground hyperfine levels. The model takes the energies from the diagonalization at each field, so that Eq. (A1) serves only as a guide. The field is a seventh coordinate of the search, bounded by |B| ≤ 10 G ([`core/d1.py`](../core/d1.py), `FieldProblem`); at each field the sublevels, the dipole matrix elements and the detuning Δ, referred to the shifted transition |2,+1⟩ → |2′,0⟩, are recomputed. The two signs of the field are not equivalent, because the polarizations of the tones are fixed with respect to the axis: reversing B exchanges the roles of m_F and −m_F in the shifts, but not in the couplings. Away from the clock field of chapter 5, the clock frequency depends on the field to first order. The model holds the field constant during the cooling; Sect. 6.7 scans it and averages the result over a quasi-static field noise.

**Transverse field.** A field component B_t perpendicular to the fiber tilts the quantization axis by θ = arctan(B_t/|B|). The model then quantizes the sublevels along the total field, diagonalized as in chapter 5, and expresses the polarization q of each tone along the field through the rotation matrix d¹_q′q(θ) ([`core/d1.py`](../core/d1.py), `Structure`): a σ beam along the fiber acquires a π component of relative amplitude sin θ/√2 and a component of the opposite σ of relative amplitude sin²(θ/2). The couplings these components open are eliminated like the other off-resonant couplings. Those of the probe and the control through excited sublevels outside the coherent blocks are near two-photon resonance at low field, so their incoherent treatment holds while their relative amplitude, of order sin θ, is small; the transverse fields of Fig. 6.6c reach tilts beyond 30°, where the computed ⟨n⟩ is an estimate of the degradation rather than a converged value. The emission pattern of the decay is kept along the fiber axis.

## C. Search

The search for the default start begins at the optimum of chapter 5, with B at the clock field, and is repeated from the same settings at the opposite field; the better of the two optima is kept, and the other is recorded in the results. The searches for the colder and the hotter start begin at the default optimum; no step of the field lowers their log⟨n⟩ by more than 10⁻⁴, so that they keep the field of the default start. Every search uses the pattern search of chapter 4, Appendix D, with the step of the field 0.5 G and its tolerance 0.01 G, and with the doubling steps from its first iteration.
