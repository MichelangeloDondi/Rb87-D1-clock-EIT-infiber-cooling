# Appendix 12. The pump laser

<!-- begin nav -->
[← 11. The D2 line](../11_d2_line/README.md) · [12. Optical pumping with an additional laser](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [13. Optical pumping by a second tone on the EOM →](../13_second_drive/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The pump in the trajectories](#a-the-pump-in-the-trajectories) · [B. The photons that empty |1,0⟩ and |1,+1⟩](#b-the-photons-that-empty-10-and-11) · [C. The coordinates of the search](#c-the-coordinates-of-the-search)
<!-- end contents -->

## A. The pump in the trajectories

The pump is one more tone of the model of [chapter 10](../10_trajectories/README.md), σ⁻ and forward. Its couplings are eliminated, so that each gives a light shift and a scattering rate. For a coupling of Rabi frequency Ω and detuning D the rate is

```math
R = \frac{\Gamma \Omega^2}{\Gamma^2 + 2\Omega^2 + 4D^2}. \qquad (12.1)
```

Every excited sublevel within reach enters with its own Ω and D, from the diagonalization of its line in the field and in the local depth of the lattice. For a pump on the other line of the doublet, the sublevels and the width Γ are those of that line, and the recoil is that of the cooling light ([`core/d1.py`](../../core/d1.py)). The Rabi frequency follows the guided mode as that of the other tones. The pump adds no coherence between ground sublevels. This holds as long as it stays away from the two-photon resonances with the other tones, and the model refuses settings where a pair of them lies within 5 MHz. On the D2 line the pump and the F = 2 repumper form such a pair on |1,0⟩ and |2,−2⟩, and the search leaves out the settings that bring them close.

The code names the strength of the pump by its reduced Rabi frequency, which the dipole factor of a transition multiplies ([`core/pumping.py`](../../core/pumping.py)).

## B. The photons that empty |1,0⟩ and |1,+1⟩

[Chapter 12](README.md#transition-and-dark-state-of-the-pump) follows an atom of |1,0⟩ or |1,+1⟩ under the pump alone. Let Q be the matrix of the probabilities that one pump photon takes the atom from one of these two sublevels to the other, or back to the same one. Let R′ be that of the probabilities that it takes the atom to one of the other six. The mean number of photons until the atom leaves, and the probability of each sublevel in which it then sits, are

```math
N = (1 - Q)^{-1}\begin{pmatrix}1\\ 1\end{pmatrix}, \qquad P = (1 - Q)^{-1} R'. \qquad (12.2)
```

On the D1 line without field and lattice, |1′,−1⟩ decays to |1,−1⟩ and to |1,0⟩ with the probability 1/12 each. An atom of |1,0⟩ then needs 12/11 photons and ends in |1,−1⟩ with the probability 1/11. The test of the module checks both values ([`core/test_ensemble.py`](../../core/test_ensemble.py)).

## C. The coordinates of the search

The detuning of the pump is that from |1,0⟩ → |1′,−1⟩ on the axis, with the shifts of the lattice and the field. A step of the other settings therefore leaves the pump on the same shell of the core. Its power is searched on a logarithmic scale. The back-reflection stays at its value without the pump, and the field at that of the map. A third round also steps the frequency of the acousto-optic modulator. Only the search of the D2 line reached it, and no step lowered ⟨n⟩ there. On the D2 line the trajectories hold the whole tensor light shift ([Appendix 11](../11_d2_line/APPENDIX.md#d-trajectories-with-the-whole-tensor-light-shift)).

The scan of Fig. 12.5 refers the tones to the transitions shifted at each field, as a new calibration would. Its crosses hold the frequencies, the powers and the polarizations of all tones at the clock field and move the field alone.
