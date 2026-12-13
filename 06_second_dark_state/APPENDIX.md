# Appendix 6. Second dark resonance

<!-- begin nav -->
[← 5. Zeeman and Stark shifts](../05_stark_zeeman/README.md) · [6. Second dark resonance](README.md) · [All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [7. F′ = 1 interference →](../07_f1_interference/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. Two coherent blocks](#a-two-coherent-blocks) · [B. Magnetic field as a setting](#b-magnetic-field-as-a-setting) · [C. Search](#c-search)
<!-- end contents -->

## A. Two coherent blocks

The model is that of chapter 5 with two coherent blocks in place of one ([`core/d1.py`](../core/d1.py), `SECOND_BLOCK`). The clock block holds |1,−1⟩, |2,+1⟩ and |2′,0⟩. The second block holds |1,0⟩, |2,+2⟩ and |2′,+1⟩. In each block the probe drives the transition from F = 1 and the control drives that from F = 2. The dipole matrix elements and the energies are those of the diagonalization (Appendix A of chapter 5). Each block is written in its own rotating frame, in which the probe and the control are time independent. Each block carries the axial motion as in chapter 2. All the other couplings of the four tones are eliminated as in Appendix C of chapter 3.

The density matrix has no coherence between the two blocks. The tones propagate along the fiber axis and are σ⁺ or σ⁻, so that a product of two couplings changes m_F by 0 or ±2. The ground sublevels of the two blocks differ in m_F by 1 (|1,−1⟩ and |1,0⟩ or |2,+1⟩ and |2,+2⟩) or by 3 (|1,−1⟩ and |2,+2⟩). Their excited sublevels differ by 1. No coherent coupling connects the blocks. Spontaneous decay feeds a ground coherence only from a coherence between excited sublevels. Each block has one such coherence and none connects the two blocks. The block-diagonal form is therefore exact within the model.

## B. Magnetic field as a setting

In a field B along the axis, the two-photon resonance of the second pair is displaced from that of the clock pair by

```math
\big[E(2,+2) - E(1,0)\big] - \big[E(2,+1) - E(1,-1)\big] = (g_2 - g_1) \mu_B B + O(B^2) \approx h \times 1.40\ \mathrm{MHz/G} \times B, \qquad (A1)
```

with g₂ = −g₁ ≈ 1/2 the Landé factors of the two ground hyperfine levels. The model takes the energies from the diagonalization at each field, so that Eq. (A1) serves only as a guide. The field is a seventh coordinate of the search and is bounded by |B| ≤ 50 G ([`core/d1.py`](../core/d1.py), `FieldProblem`). At each field the model recomputes the sublevels and the dipole matrix elements. It also recomputes the detuning Δ, referred to the shifted transition |2,+1⟩ → |2′,0⟩. The two signs of the field are not equivalent, because the polarizations of the tones are fixed with respect to the axis. Reversing B exchanges the roles of m_F and −m_F in the shifts. It leaves the couplings unchanged. Away from the clock field of chapter 5, the clock frequency depends on the field to first order. The model holds the field constant during the cooling. The chapter scans it and averages the result over a quasi-static field noise ([Magnetic field](README.md#magnetic-field)).

**Transverse field.** A field component B_t perpendicular to the fiber tilts the quantization axis by θ = arctan(B_t/|B|). The model then quantizes the sublevels along the total field, diagonalized as in chapter 5. It expresses the polarization q of each tone along the field through the rotation matrix d¹_q′q(θ) ([`core/d1.py`](../core/d1.py), `Structure`). A σ beam along the fiber acquires a π component of relative amplitude sin θ/√2. It also acquires a component of the opposite σ of relative amplitude sin²(θ/2).

With a transverse field the density matrix is no longer block diagonal. The model takes the full density matrix of the sixteen sublevels and the axial motion ([`core/d1.py`](../core/d1.py), `CoherentModel`). The probe drives every F = 1 sublevel coherently and the control drives every F = 2 sublevel coherently, through every component of their polarizations along the field. The Λ systems that these components open are therefore coherent near two-photon resonance at low field.

Every other coupling is eliminated. A tone drives the ground sublevels g of one hyperfine level into an excited sublevel with the amplitudes

```math
c_g = \frac{\Omega_g/2}{D_g + i\Gamma_g/2},
```

where D_g is the detuning and Γ_g the width saturated by the coupling. The tone couples these sublevels through the light shift and the decay

```math
S_{gg'} = \frac{\Omega_g^{*} c_{g'} + c_g^{*} \Omega_{g'}}{4}, \qquad K_{gg'} = \Gamma c_g^{*} c_{g'}.
```

On the diagonal these are the light shift and the rate of the eliminated couplings of the field along the fiber. Off the diagonal they are the Raman couplings that the tilt opens between the Zeeman sublevels of one hyperfine level. With the field along the fiber both matrices are diagonal, and the model reduces to the coherent blocks. The emission pattern of the decay is kept along the fiber axis.

## C. Search

The search for the initial temperature of 200/30 µK begins at the optimum of chapter 5, with B at the clock field. It is repeated from the same settings at the opposite field. The better of the two optima is kept. The other is continued until it converges and is recorded in the results ([The optimum at high field](README.md#the-optimum-at-high-field)). The searches for the initial temperatures of 100/15 and 400/60 µK begin at the optimum for 200/30 µK. No step of the field lowers their log⟨n⟩ by more than 10⁻⁴, so that they keep the field of the optimum for 200/30 µK. Every search uses the pattern search of Appendix D of chapter 4. The step of the field is 0.5 G and its tolerance is 0.01 G. The doubling steps start from the first iteration.
