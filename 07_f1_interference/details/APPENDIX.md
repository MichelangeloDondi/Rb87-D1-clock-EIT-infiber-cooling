# Appendix 7. F′ = 1 interference

<!-- begin nav -->
[← 6. Second dark resonance](../../06_second_dark_state/README.md) · [7. F′ = 1 interference](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [8. Frozen three-dimensional cloud →](../../08_cloud/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. Two excited sublevels per block](#a-two-excited-sublevels-per-block) · [B. Dark state on F′ = 1](#b-dark-state-on-f--1) · [C. Search](#c-search)
<!-- end contents -->

## A. Two excited sublevels per block

The model is that of chapter 6, with the excited sublevel of F′ = 1 that the probe and the control reach from each pair added to its coherent block ([`core/d1.py`](../../core/d1.py), `CLOCK_F1_BLOCK` and `SECOND_F1_BLOCK`): the clock block holds |1,−1⟩, |2,+1⟩, |2′,0⟩ and |1′,0⟩, and the second block |1,0⟩, |2,+2⟩, |2′,+1⟩ and |1′,+1⟩. In each block the probe drives both transitions from the F = 1 sublevel and the control both transitions from the F = 2 sublevel, with the dipole matrix elements of the diagonalization of chapter 5, Appendix A. The coherence between the two excited sublevels of a block is kept in the master equation, and each of them decays through its own jump operators, so that the cross terms of the spontaneous decay, the interference of the two sublevels in emission, are omitted. The two sublevels are 816.66 MHz apart, about 140 natural widths, but the probe and the control drive their coherence, which is static in the frame of the block, so that these terms do not average out over their beat. Leaving them out is an approximation of this model, which the [known limitations](../../docs/LIMITATIONS.md) list among the refinements still to come. The argument of chapter 6, Appendix A, for the absence of coherence between the blocks holds unchanged, since the added sublevels have the m_F of the excited sublevel of their block.

## B. Dark state on F′ = 1

At zero field, the dipole matrix elements A_q[e, g] of chapter 3, Eq. (A1), of the clock block are, in units of the reduced matrix element,

```math
\langle 2',0|d_{+1}|1,-1\rangle = \langle 1',0|d_{+1}|1,-1\rangle = \frac{1}{2\sqrt{3}}, \qquad \langle 2',0|d_{-1}|2,+1\rangle = -\langle 1',0|d_{-1}|2,+1\rangle = \frac{1}{2}. \qquad (A1)
```

The σ⁺ probe reaches both excited sublevels with the same sign, and the σ⁻ control reaches them with opposite signs. The dark state of the path through |2′,0⟩,

```math
|D\rangle \propto \Omega_c|1,-1\rangle - \Omega_p|2,+1\rangle, \qquad (A2)
```

with Ω_p and Ω_c the Rabi frequencies on the transitions to |2′,0⟩, couples to |1′,0⟩ through the probe with Ω_p and through the control with −Ω_c, so that its two amplitudes add:

```math
\langle 1',0|V|D\rangle \propto \Omega_c\Omega_p + \Omega_p\Omega_c = 2\Omega_p\Omega_c. \qquad (A3)
```

The scattering of |D⟩ through |1′,0⟩ is therefore proportional to 4Ω_p²Ω_c², where the incoherent treatment of chapters 3 to 6, which adds the rates of |1,−1⟩ and |2,+1⟩ weighted by their populations in |D⟩, gives 2Ω_p²Ω_c²: the interference doubles it. The two-photon couplings through |2′,0⟩ and |1′,0⟩ have opposite signs, and with the control detuned by Δ from F′ = 2 and by about Δ + 816.66 MHz from F′ = 1, the second reduces the first by the fraction Δ/(Δ + 816.66 MHz), a few percent at the optima of the previous chapters. In the second block the matrix elements to |1′,+1⟩ are +1/(2√3) for the probe and −1/√2 for the control, against +1/2 and +1/√6 to |2′,+1⟩, and the interference raises the scattering of its dark state through |1′,+1⟩ by a factor of 1.6 over the incoherent value.

## C. Search

The paths through F′ = 1 lie 816.66 MHz further from resonance than those through F′ = 2 and move the optimum little. The search for the initial temperature of 200/30 µK therefore begins at the optimum of chapter 6 with steps four times smaller than those of chapter 6, as the searches for the initial temperatures of 100/15 and 400/60 µKs do from the optimum for 200/30 µK. A step still doubles while the search keeps moving along its coordinate, so that a larger move remains possible. No step of the field lowers log⟨n⟩ for the initial temperatures of 100/15 or 400/60 µK by more than 10⁻⁴, so that both keep the field of the optimum for 200/30 µK. Every search uses the pattern search of chapter 4, Appendix D, with the field as in chapter 6, Appendix C.
