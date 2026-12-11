# 19. Flat profiles of both cooling beams

[← All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [Planned chapters](README.md)

**The question.** With both 795 nm beams flat across the core, every Rabi frequency is the same at every radius. So is the dark state. Only the lattice still varies. How much of the gap between the cloud and one atom on the axis does this recover? How much of it belongs to the lattice alone?

**The physics.** With uniform tones, the light shift of the narrow resonance varies only through the Stark shift of the lattice. This shift moves the detuning. The axial frequency and the Lamb–Dicke parameter follow the local depth ([chapter 8](../08_cloud/README.md#the-dressed-states-across-the-core)):

```math
\delta_+(r) \simeq \frac{\Omega_c^2}{4\Delta(r)}, \qquad \Delta(r) = \Delta + \omega_S\left[1 - p(r)\right], \qquad \omega_z(r) = \omega_z p(r)^{1/2}, \qquad A_-(r) \simeq \frac{(2\eta)^2\Omega_p^2}{\Gamma p(r)^{1/2}}. \qquad (P1)
```

The last is the cooling rate on the narrow resonance, [Eq. (0.28)](../00_theory/README.md#011-cooling-condition-and-cooling-limit), with the local Lamb–Dicke parameter 2η p(r)^{−1/4}. It grows toward the wall. What remains of the mismatch between δ₊(r) and ω_z(r) comes from the lattice. One part is the Stark shift of the D1 line, 31.29 MHz on the axis and falling toward the wall ([Sect. 0.19](../00_theory/README.md#019-the-light-shifts-of-the-lattice)), against Δ/2π = 37.6 MHz at the optimum of chapter 10. The other is the fall of ω_z(r) as the square root of the depth. The flat beams spread their power over a larger area. This costs little, since the optimum of chapter 10 needs 0.141 µW of forward power at the atoms.

**The plan.** The base is the model completed in Part IV. Both cooling beams take the flat profile of [Flat profile of one cooling beam](18_flat_one_beam.md) and the lattice the LP01 mode. The result is compared with the base and with the better case of that chapter. The search starts at the optimum of that case. It reports ⟨n⟩ after 10 ms and 1 − P₀. It also reports the fraction of atoms lost and the spread of the offset ε(r) across the cloud. Finally it reports the tolerance to a difference in size or centering between the two flat beams. Two limits test the code. For an atom on the axis, with the flat beams normalized to the intensities of the base there, it must reproduce the base. With the lattice made uniform as well, frozen atoms at every radius must cool as one atom on the axis at the same depth.

**What it will tell the experiment.** Whether shaping both launches is worth the effort. Also how much of the remaining gap belongs to the lattice, the question of [Flat lattice](20_flat_lattice.md). The test is ⟨n⟩ against the launches of both beams. It also reads the width of the red motional sideband, which the spread of ω_z across the cloud broadens. The cost is a shaped and stable launch for each beam, with the near-field images that verify it.
