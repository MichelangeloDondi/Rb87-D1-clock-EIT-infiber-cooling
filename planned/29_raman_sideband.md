# 29. Raman and degenerate Raman sideband cooling

[← All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [Planned chapters](README.md)

**The question.** Raman sideband cooling drives the red sideband of a two-photon transition and returns the atom by optical pumping, and degenerate Raman sideband cooling does so between Zeeman sublevels that the field makes degenerate with the motion. With one or two lasers besides the lattice, can either cool the cloud as well as EIT cooling, and how sensitive is each to the field?

**The physics.** In degenerate Raman sideband cooling the Zeeman splitting of neighboring ground sublevels equals the axial frequency,

```math
|g_F|\mu_B B = \hbar\omega_z, \qquad (P1)
```

so that |F, m, n⟩ and |F, m − 1, n − 1⟩ are degenerate, and a Raman coupling between them removes a quantum at no cost in energy. Light σ⁺ about the field, which a guided beam can be ([Sect. 0.17](../00_theory/details/SUBLEVELS.md#017-light-along-the-fiber-and-its-selection-rules)), pumps the atom back toward |2,+2⟩, dark to σ⁺ on F = 2 → F′ = 2, rarely changing n in the Lamb–Dicke regime ([chapter 0, Sect. 0.7](../00_theory/details/MOTION.md#07-the-trapped-atom-and-its-motional-sidebands)). With one laser, the lattice itself gives the Raman coupling: a circular component of its light acts as a field along the fiber ([Sect. 0.19](../00_theory/details/SUBLEVELS.md#019-the-light-shifts-of-the-lattice)), and one that varies along the standing wave, with the real field tilted, couples neighboring sublevels with a change of n. With two lasers it comes from two 795 nm tones. Resolved Raman cooling of the clock pair adds a pumping tone to a far-detuned probe and control, where EIT cooling lets the control return the atom ([Sect. 0.11](../00_theory/details/RATES.md#011-cooling-condition-and-cooling-limit)). The price is the field: the ground sublevels move by 0.70 MHz/G per unit of m_F ([Sect. 0.15](../00_theory/details/SUBLEVELS.md#015-hyperfine-structure-and-zeeman-sublevels)), where the clock pair moves at second order. Since ω_z falls off the axis, Eq. (P1) holds on one circle only, like the cooling condition of EIT ([chapter 8](../08_cloud/details/MODEL.md#the-dressed-states-across-the-core)).

**The plan.** Closed forms come first, as in chapter 0, for the cooling rate and limit from the Raman Rabi frequency and the pumping rate. One atom on the axis in the master equation must reproduce them in the Lamb–Dicke limit, and the cloud follows in the model completed in Part IV. Each scheme is optimized with its own settings, the field and its tilt included, and reports ⟨n⟩ after 10 ms, 1 − P₀, the fraction of atoms lost, the population outside the dark sublevel and the tolerance to field noise.

**What it will tell the experiment.** Whether either scheme suits this fiber better than EIT cooling of the clock pair, and what field stability it needs. The test is the Raman resonance against the field, then ⟨n⟩ from the sideband asymmetry. The one-laser version costs a wave plate in one lattice beam and a small transverse field, and the two-laser version a second set of 795 nm tones.
