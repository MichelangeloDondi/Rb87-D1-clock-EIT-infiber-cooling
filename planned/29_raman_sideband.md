# 29. Raman and degenerate Raman sideband cooling

[← All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [Planned chapters](README.md)

**The question.** Raman sideband cooling drives the red sideband of a two-photon transition and returns the atom by optical pumping [1, 2]. Degenerate Raman sideband cooling does so between Zeeman sublevels that the field makes degenerate with the motion. Vuletić, Chin, Kerman and Chu introduced it for cesium in an optical lattice [3, 4]. With one or two lasers besides the lattice, can either cool the cloud as well as EIT cooling? How sensitive is each to the field?

**The physics.** In degenerate Raman sideband cooling the Zeeman splitting of neighboring ground sublevels equals the axial frequency,

```math
|g_F|\mu_B B = \hbar\omega_z, \qquad (P1)
```

so that |F, m, n⟩ and |F, m − 1, n − 1⟩ are degenerate. A Raman coupling between them removes a quantum at no cost in energy. Light σ⁺ about the field, which a guided beam can be ([Sect. 0.17](../00_theory/README.md#017-light-along-the-fiber-and-its-selection-rules)), pumps the atom back toward |2,+2⟩. This sublevel is dark to σ⁺ on F = 2 → F′ = 2. The pumping rarely changes n in the Lamb–Dicke regime ([Sect. 0.7 of chapter 0](../00_theory/README.md#07-the-trapped-atom-and-its-motional-sidebands)). The Raman coupling comes from different sources in the two versions:

| Version | Source of the Raman coupling |
| --- | --- |
| One laser | The lattice itself. A circular component of its light acts as a field along the fiber ([Sect. 0.19](../00_theory/README.md#019-the-light-shifts-of-the-lattice)). A component that varies along the standing wave, with the real field tilted, couples neighboring sublevels with a change of n. |
| Two lasers | Two 795 nm tones. |

Resolved Raman cooling of the clock pair adds a pumping tone to a far-detuned probe and control. In EIT cooling the control returns the atom ([Sect. 0.11](../00_theory/README.md#011-cooling-condition-and-cooling-limit)). It needs a stable field. The ground sublevels move by 0.70 MHz/G per unit of m_F ([Sect. 0.15](../00_theory/README.md#015-hyperfine-structure-and-zeeman-sublevels)), where the clock pair moves at second order. Since ω_z falls off the axis, Eq. (P1) holds on one circle only, like the cooling condition of EIT ([chapter 8](../08_cloud/README.md#the-dressed-states-across-the-core)).

**The plan.** Closed forms come first, as in chapter 0, for the cooling rate and limit from the Raman Rabi frequency and the pumping rate. One atom on the axis in the master equation must reproduce them in the Lamb–Dicke limit. The cloud follows in the model completed in Part IV. Each scheme is optimized with its own settings, the field and its tilt included. It reports ⟨n⟩ after 10 ms and 1 − P₀. It also reports the fraction of atoms lost, the population outside the dark sublevel and the tolerance to field noise.

**What it will tell the experiment.** Whether either scheme suits this fiber better than EIT cooling of the clock pair, and what field stability it needs. The test is the Raman resonance against the field, then ⟨n⟩ from the sideband asymmetry. The one-laser version costs a wave plate in one lattice beam and a small transverse field. The two-laser version costs a second set of 795 nm tones.

## References

1. C. Monroe, D. M. Meekhof, B. E. King, S. R. Jefferts, W. M. Itano, D. J. Wineland, and P. Gould, Phys. Rev. Lett. **75**, 4011 (1995).
2. S. E. Hamann, D. L. Haycock, G. Klose, P. H. Pax, I. H. Deutsch, and P. S. Jessen, Phys. Rev. Lett. **80**, 4149 (1998).
3. V. Vuletić, C. Chin, A. J. Kerman, and S. Chu, Phys. Rev. Lett. **81**, 5768 (1998).
4. A. J. Kerman, V. Vuletić, C. Chin, and S. Chu, Phys. Rev. Lett. **84**, 439 (2000).
