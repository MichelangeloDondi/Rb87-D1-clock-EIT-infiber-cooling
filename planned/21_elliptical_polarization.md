# 21. Elliptical polarization

[← All chapters](../README.md#cooling-models-and-numerical-results) · [Index](../INDEX.md) · [Planned chapters](README.md)

**Research objective.** Every chapter takes the forward beam purely σ⁻ and the backward beam purely σ⁺ about the field. These pure polarizations remain the default of the model. The chapter compares them with a polarization extinction ratio of 10 dB, at which the opposite circular polarization carries a tenth of the power of the intended one. If the ellipticity of each beam becomes a setting, is an admixture of the opposite polarization useful? It would empty sublevels that no tone reaches. Or is it only a tolerance? How pure must the polarization be at the atoms?

**Physical model.** A beam guided along the fiber has only σ⁺ and σ⁻ components about a field along it ([Sect. 0.17 of chapter 0](../00_theory/README.md#017-light-along-the-fiber-and-its-selection-rules)). Each product of two couplings changes m_F by 0 or ±2. This keeps the clock pair and the second Λ system apart ([Sect. 0.20](../00_theory/README.md#020-the-second-λ-system), [Appendix A of chapter 6](../06_second_dark_state/APPENDIX.md#a-two-coherent-blocks)). The rule holds for elliptical beams. Every sublevel can then be reached from both sides, so the coherent blocks grow to all the ground sublevels of one parity of m_F:

| Block | Joins | Through |
| --- | --- | --- |
| Clock pair | Its mirror |1,+1⟩, |2,−1⟩ | |F′,0⟩ and |2′,±2⟩ |
| Second Λ system | |2,−2⟩ and |2,0⟩ | |F′,±1⟩ |

The σ⁻ part of the probe drives |1,−1⟩ → |2′,−2⟩ out of the dark state ([Known limitations](../docs/LIMITATIONS.md#effects-omitted-from-the-cooling-models)). With the control it forms a further Λ system with |2,−1⟩. Through the Zeeman shifts the field decides which of these Λ systems lie near two-photon resonance, as for the second one ([Sect. 0.21](../00_theory/README.md#021-the-optimum-near-zero-field)). An admixture can also help empty |2,−2⟩, which only the F = 2 repumper empties now ([Design choices](../DESIGN.md#sign-of-the-acousto-optic-frequency-shift)). Whether the gain or the loss prevails is not computed yet.

**Numerical protocol.** The base is the model of Part IV, with the field along the fiber. The blocks become the two parity classes of m_F, coherent through both excited hyperfine levels. The ellipticity of each beam and the relative orientation of the two ellipses about the axis join the settings, searched from the optimum of the base. The search reports ⟨n⟩ after 10 ms and 1 − P₀. It also reports the fraction outside the clock pair, the fraction of atoms lost and the tolerance of the base to a small ellipticity. The base is also computed at 10 dB in each beam, over the relative orientation of the two ellipses. Its settings are first held and then searched again. With circular polarizations the enlarged blocks must reproduce the base. For an atom at rest they are compared with all sixteen sublevels kept coherent. [Transverse stretched Λ system](27_transverse_stretched.md) also needs this model.

**Experimental decision.** Whether the polarization of each beam is a setting or a tolerance, and the purity it requires. The polarization in the core is inferred from the light that leaves the fiber in both directions. It uses a polarimeter and the residual birefringence of the fiber characterized at 795 nm. A useful ellipticity costs one wave plate per beam, and a tolerance costs that polarization measurement.
