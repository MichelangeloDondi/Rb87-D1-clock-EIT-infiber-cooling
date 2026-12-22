# 23. Elliptical polarization

[← All chapters](../../README.md#chapters) · [Index](../INDEX.md) · [Planned chapters](README.md)

## Research objective

Every chapter takes the forward beam purely σ⁻ and the backward beam purely σ⁺ about the field. These pure polarizations remain the default of the model. The chapter compares them with a polarization extinction ratio of 10 dB, at which the opposite circular polarization carries a tenth of the power of the intended one. If the ellipticity of each beam becomes a setting, is an admixture of the opposite polarization useful? It would empty sublevels that no tone reaches. Or is it only a tolerance? How pure must the polarization be at the atoms?

![Mean occupation after 10 ms with pure and with impure polarizations](../../images/optics_purity.png)

*__Fig. 6 of [Optics on the fiber axis](../OPTICS.md#polarization-purity-at-10-db). The cost of impure polarizations.__ ⟨n⟩ after 10 ms for one atom on the axis with pure tones and with the opposite circular polarization 10 dB below each tone, as an incoherent estimate.*

## Physical model

A beam guided along the fiber has only σ⁺ and σ⁻ components about a field along it ([Sect. T.17 of the theory](../../theory/d1_line.md#t17-light-along-the-fiber-and-its-selection-rules)). Each product of two couplings changes m_F by 0 or ±2. This keeps the clock pair and the second Λ system apart ([Sect. T.20](../../theory/magnetic_field.md#t20-the-second-λ-system), [Appendix A of chapter 6](../../chapters/06_second_dark_state/APPENDIX.md#a-two-coherent-blocks)). With elliptical beams every sublevel can be reached from both sides, so the coherent blocks grow to all the ground sublevels of one parity of m_F. The clock pair joins its mirror |1,+1⟩, |2,−1⟩ through |F′,0⟩ and |2′,±2⟩. The second Λ system joins |2,−2⟩ and |2,0⟩ through |F′,±1⟩.

The σ⁻ part of the probe drives |1,−1⟩ → |2′,−2⟩ out of the dark state ([Limitations](../LIMITATIONS.md#effects-omitted-from-the-cooling-models)). With the control it forms a further Λ system with |2,−1⟩. The field decides which of these Λ systems lie near two-photon resonance. An admixture can also help empty |2,−2⟩, which only the F = 2 repumper empties now ([Design choices](../DESIGN.md#sign-of-the-acousto-optic-frequency-shift)).

## Numerical protocol

The base is the model of Part IV, with the field along the fiber. The blocks become the two parity classes of m_F, coherent through both excited hyperfine levels. The ellipticity of each beam and the relative orientation of the two ellipses about the axis join the settings, searched from the optimum of the base. The search reports ⟨n⟩ after 10 ms and 1 − P₀. It also reports the atoms lost and the tolerance of the base to a small ellipticity. The base is also computed at 10 dB in each beam, over the relative orientation of the two ellipses. Its settings are first held and then searched again. With circular polarizations the enlarged blocks must reproduce the base. For an atom at rest they are compared with all sixteen sublevels kept coherent. [Transverse stretched Λ system](29_transverse_stretched.md) also needs this model.

## Experimental decision

Whether the polarization of each beam is a setting or a tolerance, and the purity it requires. The polarization in the core is inferred from the light that leaves the fiber in both directions. It uses a polarimeter and the residual birefringence of the fiber characterized at 795 nm. A useful ellipticity costs one wave plate per beam, and a tolerance costs that polarization measurement.
