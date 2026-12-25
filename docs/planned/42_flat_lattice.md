# 42. Flat lattice

[← All chapters](../../README.md#chapters) · [Index](../INDEX.md) · [Planned chapters](README.md)

## Research objective

With the lattice flat as well at 500 mW per beam, every local quantity inside the flat region takes one value. The radial potential becomes a box. Does the cloud then cool as one atom on the axis does, at the depth of the flat lattice?

## Physical model

At a fixed power the depth is inversely proportional to the area over which the profile spreads the power, and ω_z and η follow the depth ([Sect. T.7 of the theory](../../theory/motion.md#t7-the-trapped-atom-and-its-motional-sidebands)):

```math
U \propto \frac{P_t}{\mathcal{A}}, \qquad \mathcal{A} = \int p_t dA, \qquad \omega_z \propto U^{1/2}, \qquad \eta \propto U^{-1/4}, \qquad (P1)
```

with P_t the power of each lattice beam and 𝒜 the effective area of its intensity profile p_t, relative to its maximum. A flat top filling much of the core has a larger effective area than the assumed mode. The lattice is then shallower, binds fewer axial levels and has a larger η. However, inside the flat region the Stark shift, ω_z and η take one value. With the flat cooling beams of [Flat profiles of both cooling beams](41_flat_both_beams.md) so does every Rabi frequency. The narrow resonance can then meet the red sideband for every atom at once ([chapter 8](../../chapters/08_cloud/README.md#the-dressed-states-across-the-core)). The atoms cross the box freely and reflect at its edge. There every quantity falls steeply and the remaining inhomogeneity lives. Outside the fiber the lattice beams stay nearly Gaussian. The profile therefore changes where the atoms enter the core ([Optical lattice and atom loading](../APPARATUS.md#optical-lattice-and-atom-loading)).

## Numerical protocol

The base is [Flat profiles of both cooling beams](41_flat_both_beams.md), with the lattice flat at 500 mW per beam. The radial motion becomes free flight in the box, with the edge of the measured profile. The cloud becomes the atoms bound inside the box, since a cut at a tenth of the depth on the axis has no meaning in a box. The default initial temperature of 200/30 µK is kept. The compression into a box is stated as an open input. The search reports ⟨n⟩ after 10 ms and 1 − P₀. It also reports the fraction of atoms lost, the depth and the number of bound axial levels. Frozen atoms in a uniform box must reproduce one atom on the axis at the same depth. The width of the edge is varied to measure its weight. With the LP01 lattice the code must reproduce the base.

## Experimental decision

Whether a flat lattice is worth its loss of depth, or needs the power of [Lattice power](../../chapters/16_light_powers/README.md). With every atom at the same ω_z, the motional sidebands of the cloud narrow to those of one atom. This is a direct test of the flatness. Their frequency measures the depth. The cost is a shaped 1064 nm launch ([README, Fig. 10](../../README.md#what-i-built-for-this-experiment)). It must be held stable during the transport.
