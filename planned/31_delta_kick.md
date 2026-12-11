# 31. Delta-kick cooling

[← All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [Planned chapters](README.md)

**The question.** An atom in the axial ground level is localized within z₀ of its site, which does not make it slow. Released along the fiber for interferometry ([Applications](../docs/APPLICATIONS.md)), what axial velocity spread does the cooled cloud have? How much can delta-kick cooling gain inside the fiber? It is a brief harmonic potential that narrows the spread [1].

**The physics.** The ground level of the site has the momentum spread ħ/2z₀, with the harmonic length z₀ = (ħ/2mω_z)^{1/2} ([Sect. 0.7 of chapter 0](../00_theory/README.md#07-the-trapped-atom-and-its-motional-sidebands)). This spread is several photon momenta at the axial frequency of this lattice. Released at once, the atoms keep this spread. Lowered adiabatically before the release, an atom of the lowest band leaves with a velocity within the first Brillouin zone, |v| ≤ ħk_t/m. Atoms without phase coherence between sites fill the zone. After a free expansion for a time t, each atom has moved by vt from its initial position z_i. A harmonic potential of angular frequency ω_lens, applied for a time τ short against t, removes this correlation:

```math
v_\mathrm{f} = v - \omega_\mathrm{lens}^2\tau\left(z_\mathrm{i} + vt\right), \qquad \omega_\mathrm{lens}^2\tau = \frac{1}{t} \Rightarrow v_\mathrm{f} = -\frac{z_\mathrm{i}}{t}. \qquad (P1)
```

The final spread is the initial length of the cloud over t. The column of atoms that the loading leaves in the fiber therefore decides how long the expansion must be. In the vertical fiber the released atoms fall along it ([A vertical fiber](../DESIGN.md#a-vertical-fiber)). One guided beam can keep them in the core while they expand. The potential of the kick is an open choice. It can be pulsed coils around the fiber, acting on a field-sensitive sublevel, or light whose intensity varies along the fiber.

**The plan.** The start is the cloud after 10 ms of cooling in the model completed in Part IV, atom by atom. The axial levels are mapped onto free velocities by a sudden release and by an adiabatic lowering of the lattice. The atoms then expand in one dimension along the fiber, with gravity and the radial guide, and receive the kick of Eq. (P1) with the anharmonicity of the chosen potential. The lowering time, t, ω_lens and τ are optimized. The chapter reports the final velocity spread and its equivalent temperature. It also reports the atoms lost to the wall and the length of the cloud. The free expansion of a Gaussian state is checked against its closed form, and a perfect harmonic kick against Eq. (P1).

**What it will tell the experiment.** Whether the axial ground state is the best start for an interferometer in the fiber, and which expansion time and potential it needs. The test is the axial velocity spread. It is read from the width of velocity-selective Raman transitions. The counter-propagating cooling beams drive them with the momentum 2ħk. The cost is the source of the kick.

## References

1. T. Kovachy, J. M. Hogan, A. Sugarbaker, S. M. Dickerson, C. A. Donnelly, C. Overstreet, and M. A. Kasevich, Phys. Rev. Lett. **114**, 143004 (2015).
