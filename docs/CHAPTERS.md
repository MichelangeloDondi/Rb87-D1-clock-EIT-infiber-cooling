# The optimum through the chapters

[← README](../README.md) · [Index](../INDEX.md)

The table follows the optimum from chapter to chapter, with the value that the optimum of the previous chapter reaches in the model of each chapter and the main settings. [Fig. 4 of the README](../README.md#the-refinements-chapter-by-chapter) draws its first two columns.

<!-- begin headline -->
| chapter | ⟨n⟩ after 10 ms, optimum of the previous chapter | ⟨n⟩ after 10 ms, optimum | 1 − P₀ after 10 ms | Δ/2π (MHz) | Ω_p/Ω_c |
|---|---|---|---|---|---|
| [1. Three-level model](../01_three_level/README.md) | — | 1.0 × 10⁻⁴ | 7.7 × 10⁻⁵ | 244.1 | 0.0136 |
| [2. Lattice-site motion](../02_lattice_motion/README.md) | 9.8 × 10⁻² | 8.3 × 10⁻⁴ | 5.6 × 10⁻⁴ | 104.1 | 0.0447 |
| [3. D1 manifold](../03_d1_manifold/README.md) | 3.6 × 10⁻³ | 1.7 × 10⁻³ | 1.3 × 10⁻³ | 80.8 | 0.0527 |
| [4. Single-laser tone generation](../04_eom_aom/README.md) | 1.5 × 10⁻¹ | 3.3 × 10⁻² | 2.2 × 10⁻² | 28.5 | 0.117 |
| [5. Zeeman and Stark shifts](../05_stark_zeeman/README.md) | 2.6 × 10⁻² | 2.5 × 10⁻² | 1.8 × 10⁻² | 23.7 | 0.0948 |
| [6. Second dark resonance](../06_second_dark_state/README.md) | 2.7 × 10⁻² | 5.0 × 10⁻³ | 4.5 × 10⁻³ | 49.0 | 0.0707 |
| [7. F′ = 1 interference](../07_f1_interference/README.md) | 5.4 × 10⁻³ | 5.2 × 10⁻³ | 4.7 × 10⁻³ | 45.4 | 0.0689 |
| [8. Frozen three-dimensional cloud](../08_cloud/README.md) | 1.1 | 1.0 × 10⁻¹ | 7.1 × 10⁻² | 32.4 | 0.252 |
| [9. Radial motion](../09_radial_motion/README.md) | 7.0 × 10⁻² | 2.9 × 10⁻² | 2.1 × 10⁻² | 37.6 | 0.113 |
| [10. Quantum trajectories](../10_trajectories/README.md) | (1.817 ± 0.033) × 10⁻² | (1.817 ± 0.033) × 10⁻² | 1.5 × 10⁻² | 37.6 | 0.113 |
<!-- end headline -->

*⟨n⟩ after 10 ms from the default initial temperature, at the optimum of the previous chapter evaluated in the model of this chapter, and at this chapter's own optimum. The difference measures the weight of the refinement. 1 − P₀ is the population outside the axial ground level after 10 ms at the optimum, Δ the detuning of the control from its transition, positive above resonance, and Ω_p/Ω_c the ratio of the Rabi frequencies of the probe and the control. Up to chapter 7 the atom sits on the fiber axis. Chapters 8 and 9 give means over the cloud from the default initial temperature, and chapter 10 the mean of its trajectories with their standard error. Its search kept the settings of chapter 9, so that both columns give the trajectories there.*

## The settings

The settings themselves move with each refinement (Fig. 11). Once the second dark resonance enters, in chapter 6, the optimal field leaves the clock field of chapter 5 for <!--v:track_B_low-->52<!--/v--> to <!--v:track_B_high-->59<!--/v--> mG along the axis, which shifts the two-photon resonance of the second Λ system so that its narrow resonance, like that of the clock pair, lies on the red sideband. The back-reflection reaches its upper bound, R = <!--v:R_max-->0.5<!--/v-->, in every chapter that optimizes it, chapters <!--v:track_R-->4 to 9<!--/v-->, so that the bound, not the cooling, sets it. The chapters of the cloud hold it there with the acousto-optic frequency shift.

![The optimal settings from chapter to chapter](../images/tracking.png)

*__Fig. 11. The optimal settings from chapter to chapter.__ The optimum of each chapter for the default initial temperature. (a) The detuning of the control. (b) The Rabi frequencies of the control and the probe. (c) The two-photon detunings of the tones and between the light-shifted clock states. (d) The magnetic field along the fiber axis. (e) The frequency and (f) the index of the electro-optic modulator. (g) The forward power at the atoms. (h) The shift f_A of the acousto-optic modulator, which the backward beam passes twice in the order −1, with its drive frequency −f_A/2 on the right axis. Open markers are settings a chapter holds: the field of chapters 3 and 4, which have no Zeeman shifts, the field of chapter 5, at the clock field, and the acousto-optic frequency shift of chapter 10, at its value of chapter 9. The back-reflection, at its bound in every chapter from 4 on, is not drawn.*

## The cloud in three descriptions

Each description has its own optimum, and the three cool the same atoms: the radially bound atoms whose orbits stay inside the cut of the cloud, where the local depth falls to a tenth of its value on the axis. From the default initial temperature they are <!--v:c9_kept-->51.7<!--/v--> percent of the thermal distribution in the core. The atoms above the depth of the trap, <!--v:c9_unbound-->42.5<!--/v--> percent, and the bound atoms whose orbits reach beyond the cut count as lost ([Appendix 8B](../08_cloud/APPENDIX.md#b-thermal-distribution-and-quadrature)). Frozen at thermal radial positions ([chapter 8](../08_cloud/README.md)), the atoms cool as atoms at rest would, although each crosses the core tens of times in 10 ms. With the radial motion ([chapter 9](../09_radial_motion/README.md)), each atom moves on its orbit under the radial force of its axial levels and cools at every instant as an atom at rest at its present position would: the cloud cools from ⟨n⟩ = <!--v:c9_nstart-->2.50<!--/v--> to <!--v:c9_n10-->2.9 × 10⁻²<!--/v--> in 10 ms, with <!--v:c9_P0-->98 percent<!--/v--> in the axial ground level. Followed as quantum trajectories with the transverse recoil of the photons ([chapter 10](../10_trajectories/README.md)), the cloud cools to <!--v:c10_n10-->1.8 × 10⁻²<!--/v--> at <!--v:c10_where-->the optimum of chapter 9, which its own search, resolving changes of about 14 percent, did not move<!--/v-->, with <!--v:c10_P0-->98 percent<!--/v--> in the axial ground level. There, ⟨n⟩ after 10 ms of chapter 9 lies <!--v:c10_qs-->61 percent above<!--/v--> that of the trajectories, which differ from chapter 9 in the state each atom carries, in the force and in the loss of atoms that enter shallower sites ([the comparison](../10_trajectories/README.md#the-quasi-static-description-tested)), and the trajectories replace it.
