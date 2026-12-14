# 25. Lattice in the LP02 mode

[← All chapters](../README.md#cooling-models-and-numerical-results) · [Index](../INDEX.md) · [Planned chapters](README.md)

**Research objective.** A lattice in the LP02 mode of the core has a central lobe narrower than the fundamental mode, surrounded by a ring. Does it hold the atoms near the center of the cooling beams, where their intensity varies little? What do the ring and the excitation of the mode cost?

**Physical model.** Where the fundamental mode has the profile J₀²(j₀₁r/a_c), the LP02 mode has

```math
p_{02}(r) = J_0^2\left(\frac{j_{02}r}{a_c}\right), \qquad (P1)
```

with j₀₂ the second zero of J₀. Its central lobe ends at a_c j₀₁/j₀₂. This is closer to the axis than the zero of the fundamental mode at a_c. A shallower ring lies outside the lobe. At equal power the lobe is deeper on the axis than the fundamental mode, and it falls off much faster. The radial frequency grows and the cloud shrinks toward the axis. There the 795 nm beams in the LP01 mode are nearly uniform ([chapter 8](../08_cloud/README.md#the-dressed-states-across-the-core)). The Stark shift of the D1 line still varies across the lobe. The gain therefore depends on the ratio of the radial temperature to the depth. The ring is a second trap, in which atoms sit off the axis in weaker cooling light. The mode must be launched selectively. An admixture of the fundamental mode beats with it along the fiber and changes the depth from site to site ([Known limitations](../docs/LIMITATIONS.md#effects-omitted-from-the-cooling-models)). The loss of the mode in this fiber remains to be measured. The fiber guides many modes ([The guided mode](../docs/APPARATUS.md#the-guided-mode)).

**Numerical protocol.** The base is the model of Part IV, with the lattice in the LP02 mode at 500 mW per beam and the cooling beams in the LP01 mode. The radial potential holds the lobe and the ring. The thermal population is defined over both. The atoms of the ring are followed and reported apart. The search starts at the optimum of the base. It reports ⟨n⟩ after 10 ms in the lobe and in the ring, and 1 − P₀. It also reports the fraction of atoms lost and the tolerance to an admixture of the fundamental mode in the lattice. With the LP01 lattice the code must reproduce the base. The profile of Eq. (P1) must carry the power of each beam. Orbits across the node between the lobe and the ring must conserve their energy without photons.

**Experimental decision.** Whether a lattice in LP02 is worth a mode converter at the launch, a phase plate or a spatial light modulator, and the control of its purity. The test is the axial trap frequency, higher than in LP01 at equal power. It uses motional sideband spectroscopy. It also uses a photograph of the guided lattice light as in the [README, Fig. 6](../README.md#apparatus).
