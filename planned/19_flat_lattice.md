# 19. Flat lattice

[← All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [Planned chapters](README.md)

**The question.** With the lattice flat as well, at 500 mW per beam, every local quantity inside the flat region takes one value, and the radial potential becomes a box. Does the cloud then cool as one atom on the axis does, at the depth of the flat lattice?

**The physics.** At a fixed power the depth is inversely proportional to the area over which the profile spreads the power, and ω_z and η follow the depth ([chapter 0, Sect. 0.7](../00_theory/details/MOTION.md#07-the-trapped-atom-and-its-motional-sidebands)):

```math
U \propto \frac{P_t}{\mathcal{A}}, \qquad \mathcal{A} = \int p_t dA, \qquad \omega_z \propto U^{1/2}, \qquad \eta \propto U^{-1/4}, \qquad (P1)
```

with P_t the power of each lattice beam and 𝒜 the effective area of its intensity profile p_t, relative to its maximum. A flat top filling much of the core has a larger effective area than the assumed mode, so that the lattice is shallower, binds fewer axial levels and has a larger η. Inside the flat region, however, the Stark shift, ω_z and η take one value, and with the flat cooling beams of [Flat profiles of both cooling beams](18_flat_both_beams.md) so does every Rabi frequency: the narrow resonance can meet the red sideband for every atom at once ([chapter 8](../08_cloud/details/MODEL.md#the-dressed-states-across-the-core)). The atoms cross the box freely and reflect at its edge, where every quantity falls steeply and the remaining inhomogeneity lives. Outside the fiber the lattice beams stay nearly Gaussian, so that the profile changes where the atoms enter the core ([The lattice and the loading](../docs/APPARATUS.md#the-lattice-and-the-loading)).

**The plan.** The base is [Flat profiles of both cooling beams](18_flat_both_beams.md), with the lattice flat at 500 mW per beam. The radial motion becomes free flight in the box, with the edge of the measured profile, and the cloud becomes the atoms bound inside the box, since a cut at a tenth of the depth on the axis loses its meaning. The default initial temperature, 200/30 µK, is kept, and the compression into a box is stated as an open input. The search reports ⟨n⟩ after 10 ms, 1 − P₀, the fraction of atoms lost, the depth and the number of bound axial levels. Frozen atoms in a uniform box must reproduce one atom on the axis at the same depth, the width of the edge is varied to measure its weight, and with the LP01 lattice the code must reproduce the base.

**What it will tell the experiment.** Whether a flat lattice is worth its loss of depth, or needs the power of [Lattice of 1 W per beam](24_lattice_1w.md). With every atom at the same ω_z, the motional sidebands of the cloud narrow to those of one atom, a direct test of the flatness, and their frequency measures the depth. The cost is a shaped 1064 nm launch ([README, Fig. 5](../README.md#apparatus)), held stable during the transport.
