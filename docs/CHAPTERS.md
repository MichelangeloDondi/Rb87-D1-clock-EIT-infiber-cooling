# Optima of the chapters

[← README](../README.md) · [Index](INDEX.md)

The table follows the optimum from chapter to chapter, with the value that the optimum of the previous chapter reaches in the model of each chapter and the main settings. [Fig. 10 of the README](../README.md#chapters) draws its first two columns. There the arrow and its factor give the gain from optimizing again. The step from a filled circle to the next open square is the cost of the refinement at fixed settings. In chapter 10 the search keeps the settings of chapter 9, and both columns give its run at these settings.

The README groups the chapters in eight parts. Each of the first four starts from the model at the end of the part before it. Parts V to VII branch from Part IV, and Part VIII branches from chapter 10. Each chapter adds one physical effect or one change of the apparatus and optimizes the settings again. Each planned chapter has a page that states its question and its plan. The tables of the README give ⟨n⟩ and 1 − P₀ to two significant figures. Up to chapter 7 one atom sits on the fiber axis, and chapters 1 to 7 are also optimized from 100/15 and 400/60 µK. Chapters 8 to 10 give means over the cloud. Chapter 10 gives them at the settings of chapter 9, which its search kept. Chapter 7 is the full model of one atom on the axis. It includes the tones of one laser, the Zeeman and Stark shifts and both coherent Λ systems.

<!-- begin headline -->
| chapter | ⟨n⟩ after 10 ms, optimum of the previous chapter | ⟨n⟩ after 10 ms, optimum | 1 − P₀ after 10 ms | Δ/2π (MHz) | Ω_p/Ω_c |
|---|---|---|---|---|---|
| [1. Three-level model](../chapters/01_three_level/README.md) | — | 1.0 × 10⁻⁴ | 7.7 × 10⁻⁵ | 244.1 | 0.0136 |
| [2. Lattice-site motion](../chapters/02_lattice_motion/README.md) | 9.8 × 10⁻² | 8.3 × 10⁻⁴ | 5.6 × 10⁻⁴ | 104.1 | 0.0447 |
| [3. D1 manifold](../chapters/03_d1_manifold/README.md) | 3.6 × 10⁻³ | 1.7 × 10⁻³ | 1.3 × 10⁻³ | 80.8 | 0.0527 |
| [4. Single-laser tone generation](../chapters/04_eom_aom/README.md) | 1.5 × 10⁻¹ | 3.3 × 10⁻² | 2.2 × 10⁻² | 28.5 | 0.117 |
| [5. Zeeman and Stark shifts](../chapters/05_stark_zeeman/README.md) | 2.6 × 10⁻² | 2.5 × 10⁻² | 1.8 × 10⁻² | 23.7 | 0.0948 |
| [6. Second dark resonance](../chapters/06_second_dark_state/README.md) | 2.7 × 10⁻² | 5.0 × 10⁻³ | 4.5 × 10⁻³ | 49.0 | 0.0707 |
| [7. F′ = 1 interference](../chapters/07_f1_interference/README.md) | 5.4 × 10⁻³ | 5.2 × 10⁻³ | 4.7 × 10⁻³ | 45.4 | 0.0689 |
| [8. Frozen three-dimensional cloud](../chapters/08_cloud/README.md) | 1.1 | 1.0 × 10⁻¹ | 7.1 × 10⁻² | 32.4 | 0.252 |
| [9. Radial motion](../chapters/09_radial_motion/README.md) | 7.0 × 10⁻² | 2.9 × 10⁻² | 2.1 × 10⁻² | 37.6 | 0.113 |
| [10. Quantum trajectories](../chapters/10_trajectories/README.md) | (1.751 ± 0.036) × 10⁻² | (1.751 ± 0.036) × 10⁻² | 1.5 × 10⁻² | 37.6 | 0.113 |
<!-- end headline -->

*The two columns of ⟨n⟩ give its value after 10 ms from the default initial temperature. The first is at the optimum of the previous chapter evaluated in the model of this chapter. The second is at this chapter's own optimum. The difference measures the weight of the refinement. 1 − P₀ is the population outside the axial ground level after 10 ms at the optimum. The detuning Δ of the control from its transition is positive above resonance. The ratio Ω_p/Ω_c is that of the Rabi frequencies of the probe and the control. Up to chapter 7 the atom sits on the fiber axis. Chapters 8 and 9 give means over the cloud from the default initial temperature, and chapter 10 the mean of its trajectories with their standard error. Its search kept the settings of chapter 9, so that both columns give the trajectories there.*

## Optimized control parameters

[Fig. 11 of the README](../README.md#optimal-settings-through-the-chapters) follows the optimal settings from chapter to chapter, for the three initial temperatures and at high field.

## Worth of each model

Every chapter from the fourth on ends with settings that one laser, one EOM and one AOM can make. Each model leaves something out, so that the ⟨n⟩ it predicts is not the one that the atoms would reach. The table and Fig. 21 follow the settings of each chapter in the most complete model of the study, the quantum trajectories of chapter 10. All the clouds hold the same atoms with the same random numbers. Chapters 1 to 3 choose their tones without the constraint of one laser and are left out.

<!-- begin worth -->
| Settings from chapter | ⟨n⟩ that its model predicts | the same settings in the trajectories | atoms lost | evaluations of its search | time of its search |
|---|---|---|---|---|---|
| 4 | 3.3 × 10⁻² | (8.63 ± 0.47) × 10⁻² | 3.0 percent | 289 | 23 min |
| 5 | 2.5 × 10⁻² | (29.26 ± 1.43) × 10⁻² | 5.3 percent | 193 | 33 min |
| 6 | 5.0 × 10⁻³ | (9.87 ± 0.68) × 10⁻² | 1.9 percent | 1907 | 2.6 h |
| 7 | 5.2 × 10⁻³ | (16.18 ± 0.92) × 10⁻² | 2.1 percent | 841 | 2.4 h |
| 8 | 1.0 × 10⁻¹ | (5.37 ± 0.27) × 10⁻² | 3.8 percent | 659 | 10.9 h |
| 9 | 2.9 × 10⁻² | (1.69 ± 0.14) × 10⁻² | 2.3 percent | 309 | 3.8 h |
| 10 | 1.8 × 10⁻² | (1.55 ± 0.13) × 10⁻² | 2.4 percent | 11 | 6.3 h |
<!-- end worth -->

![The mean occupation that each model predicts and that its settings reach in the quantum trajectories, and the time of each search](../images/worth.png)

*__Fig. 21. The worth of each model.__ (a) ⟨n⟩ after 10 ms that the model of each chapter predicts at its own optimum (open squares), and ⟨n⟩ of the moving cloud at the same settings (filled circles). (b) The computing time of the search of each chapter on ten cores.*

Only the models that move the atoms find the right settings. The optimum of chapter 7, for one atom on the axis, takes the cloud to ⟨n⟩ = <!--v:worth_axis_n-->(16.2 ± 0.9) × 10⁻²<!--/v-->. That is <!--v:worth_axis-->10.4<!--/v--> ± <!--v:worth_axis_err-->1.1<!--/v--> times the value at the settings of chapter 10, and <!--v:worth_axis_factor-->31<!--/v--> times what the model of chapter 7 predicts. The settings of chapters 4 and 5, which leave out the second Λ system, end <!--v:worth_early-->6 to 19<!--/v--> times higher. The frozen cloud of chapter 8 finds settings that give <!--v:worth_frozen_n-->(5.37 ± 0.27) × 10⁻²<!--/v-->, and predicts <!--v:worth_frozen-->1.9<!--/v--> times more, since its atoms never leave the edge of the core. The orbits of chapter 9 reach the settings of chapter 10 in a shorter search.

## Frozen, orbit-averaged and trajectory models

Each description has its own optimum. The three cool the same atoms. These are the radially bound atoms whose orbits stay inside the cut of the cloud, where the local depth falls to a tenth of its value on the axis. From the default initial temperature they are <!--v:c9_kept-->51.7<!--/v--> percent of the thermal distribution in the core. Two groups of atoms count as lost. The atoms above the depth of the trap are <!--v:c9_unbound-->42.5<!--/v--> percent. The other group is the bound atoms whose orbits reach beyond the cut ([Appendix 8B](../chapters/08_cloud/APPENDIX.md#b-thermal-distribution-and-quadrature)).

| Description | How the cloud cools |
|---|---|
| Frozen at thermal radial positions ([chapter 8](../chapters/08_cloud/README.md)) | The atoms cool as atoms at rest would. Each of them crosses the core tens of times in 10 ms |
| With the radial motion ([chapter 9](../chapters/09_radial_motion/README.md)) | Each atom moves on its orbit under the radial force of its axial levels and cools at every instant as an atom at rest at its present position would |
| As quantum trajectories with the transverse recoil of the photons ([chapter 10](../chapters/10_trajectories/README.md)) | The cloud is followed trajectory by trajectory |

With the radial motion the cloud cools from ⟨n⟩ = <!--v:c9_nstart-->2.50<!--/v--> to <!--v:c9_n10-->2.9 × 10⁻²<!--/v--> in 10 ms, with <!--v:c9_P0-->98 percent<!--/v--> in the axial ground level. At <!--v:c10_where-->the optimum of chapter 9 (its own search did not move it at a resolution of about 16 percent)<!--/v-->, the quantum trajectories cool the cloud to <!--v:c10_n10-->1.8 × 10⁻²<!--/v-->. The axial ground level holds <!--v:c10_P0-->99 percent<!--/v-->. There, ⟨n⟩ after 10 ms of chapter 9 lies <!--v:c10_qs-->68 percent above<!--/v--> that of the trajectories. The trajectories differ from chapter 9 in the state each atom carries, the force and the loss of atoms that enter shallower sites ([the comparison](../chapters/10_trajectories/README.md#validation-of-the-quasi-static-approximation)). They replace the description of chapter 9.

Frozen across the core, the cloud reaches ⟨n⟩ = <!--v:c8_prev-->1.1<!--/v--> at the settings of one atom on the axis and <!--v:c8_n10-->1.0 × 10⁻¹<!--/v--> at its own optimum ([chapter 8](../chapters/08_cloud/README.md)). Engineering the guided light is therefore a later step of the design (Part VI), after Part IV.
