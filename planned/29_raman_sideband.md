# 29. Raman and degenerate Raman sideband cooling

[← All chapters](../README.md#cooling-models-and-numerical-results) · [Index](../INDEX.md) · [Planned chapters](README.md)

**Research objective.** Raman sideband cooling drives the red sideband of a two-photon transition and returns the atom by optical pumping [1, 2]. Degenerate Raman sideband cooling does so between Zeeman sublevels that the field makes degenerate with the motion. Vuletić, Chin, Kerman and Chu introduced it for cesium in an optical lattice [3, 4]. With one or two lasers besides the lattice, can either cool the cloud as well as EIT cooling? How sensitive is each to the field?

**Physical model.** In degenerate Raman sideband cooling a step Δm = ±1 between neighboring ground sublevels costs the Zeeman energy of one axial quantum,

```math
g_F\mu_B B \Delta m = \hbar\omega_z, \qquad (P1)
```

with B the field along the quantization axis. Then |F, m, n⟩ and |F, m + Δm, n − 1⟩ are degenerate. A Raman coupling between them removes a quantum at no cost in energy. The optical pumping returns the atom against Δm, toward the sublevel of lowest Zeeman energy. For F = 2 with B > 0 this is |2,−2⟩, reached by light σ⁻ about the field. For F = 1 it is |1,+1⟩, reached by σ⁺. A guided beam can carry either ([Sect. 0.17](../00_theory/README.md#017-light-along-the-fiber-and-its-selection-rules)). Each end sublevel is dark to its light on F → F′ = F. The pumping rarely changes n in the Lamb–Dicke regime ([Sect. 0.7 of chapter 0](../00_theory/README.md#07-the-trapped-atom-and-its-motional-sidebands)). The Raman coupling comes from different sources in the two versions:

| Version | Source of the Raman coupling |
| --- | --- |
| One laser | The lattice itself. A circular component of its light shifts the sublevels as a field would ([Sect. 0.19](../00_theory/README.md#019-the-light-shifts-of-the-lattice)). It couples \|n⟩ to \|n − 1⟩ through the part of this field that is transverse to B and odd about the center of a site. For plane waves polarized across the fiber the vector iE*×E lies along the fiber. With B along the fiber it has no transverse part, and a wave plate alone cannot change that. A longitudinal component of the guided light, a tilted field or a transverse beam can provide one. Each needs its own computation of the coupling and the pumping. |
| Two lasers | Two 795 nm tones. |

Resolved Raman cooling drives a transition with Δm = 0 between the two hyperfine levels, such as |1,−1⟩ → |2,−1⟩, with far-detuned beams. Far-detuned light couples the clock pair, which differs by Δm = 2, only through the hyperfine splitting of the excited states ([sideband thermometry](../docs/THERMOMETRY.md#raman-transition-and-optical-detuning)). A pumping tone returns the atom, as the control does in EIT cooling ([Sect. 0.11](../00_theory/README.md#011-cooling-condition-and-cooling-limit)). It needs a stable field. The transition |1,−1⟩ → |2,−1⟩ moves by 1.40 MHz/G ([Sect. 0.15](../00_theory/README.md#015-hyperfine-structure-and-zeeman-sublevels)), where the clock pair moves at second order. Since ω_z falls off the axis, Eq. (P1) holds on one circle only at a given field, like the cooling condition of EIT ([chapter 8](../08_cloud/README.md#the-dressed-states-across-the-core)).

**Numerical protocol.** Closed forms come first, as in chapter 0, for the cooling rate and limit from the Raman Rabi frequency and the pumping rate. One atom on the axis in the master equation must reproduce them in the Lamb–Dicke limit. The cloud follows in the model of Part IV. Each scheme is optimized with its own settings, the field and its tilt included. It reports ⟨n⟩ after 10 ms and 1 − P₀. It also reports the fraction of atoms lost, the population outside the dark sublevel and the tolerance to field noise.

**Experimental decision.** Whether either scheme suits this fiber better than EIT cooling of the clock pair, and what field stability it needs. The test is the Raman resonance against the field, then ⟨n⟩ from the sideband asymmetry. The one-laser version costs a wave plate in one lattice beam and a small transverse field. The two-laser version costs a second set of 795 nm tones.

## References

1. C. Monroe, D. M. Meekhof, B. E. King, S. R. Jefferts, W. M. Itano, D. J. Wineland, and P. Gould, Phys. Rev. Lett. **75**, 4011 (1995).
2. S. E. Hamann, D. L. Haycock, G. Klose, P. H. Pax, I. H. Deutsch, and P. S. Jessen, Phys. Rev. Lett. **80**, 4149 (1998).
3. V. Vuletić, C. Chin, A. J. Kerman, and S. Chu, Phys. Rev. Lett. **81**, 5768 (1998).
4. A. J. Kerman, V. Vuletić, C. Chin, and S. Chu, Phys. Rev. Lett. **84**, 439 (2000).
