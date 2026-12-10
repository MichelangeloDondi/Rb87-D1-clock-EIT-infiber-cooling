# 11. Anti-trapped excited state

[← All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [Planned chapters](README.md)

**The question.** The lattice attracts the ground state and repels the excited state, while every chapter moves an excited atom in the potential of the ground state. How much does the true potential of the excited state heat the motion, and does it move the optimum of [chapter 10](../10_trajectories/README.md)?

**The physics.** At 1064 nm the polarizability of 5P₁/₂ is negative: the lattice lowers 5S₁/₂ by U and raises 5P₁/₂ by |α(5P₁/₂)/α(5S₁/₂)|U, 11.19 and 20.10 MHz at the antinode on the axis ([chapter 0, Sect. 0.19](../00_theory/details/SUBLEVELS.md#019-the-light-shifts-of-the-lattice)). Across the core and the site,

```math
V_g(r, z) = -U p(r)\cos^2(k_t z), \qquad V_e(r, z) = +\left|\frac{\alpha(5P_{1/2})}{\alpha(5S_{1/2})}\right| U p(r)\cos^2(k_t z). \qquad (P1)
```

The model moves the excited atom in V_g, shifted by a constant, so that the D1 transition has one frequency across the site. With Eq. (P1) this frequency varies across the site, which couples the excitation to the axial motion at second order in the displacement, and an excited atom is pushed away from the antinode and from the fiber axis. Each scattered photon leaves the atom excited for about 1/Γ, short against the axial period, since Γ exceeds ω_z by a factor of 19 ([Sect. 0.1](../00_theory/details/MODEL.md#01-motivation)). The motion changes little per photon, but each of the 23 photons that an atom scatters in 10 ms at the optimum of chapter 10 contributes. How this compares with the recoil, η²⟨u²⟩ quanta per photon on average ([chapter 10](../10_trajectories/details/MODEL.md#quantum-jumps-recoil-and-survival)), is not computed yet.

**The plan.** The base is chapter 10, the cloud at 200/30 µK followed as quantum trajectories along its radial orbits. The excited sublevels move in V_e, axially and radially. V_e binds nothing, but the atom stays excited for only about 1/Γ, so that the bound states of the site, extended above the barrier until ⟨n⟩ no longer changes, describe its motion. The search starts at the optimum of chapter 10, moves only on differences larger than the statistical error, and reports ⟨n⟩ after 10 ms, the population 1 − P₀ outside the axial ground level, the fraction of atoms lost, the radial energy gained and the tolerances. With V_e replaced by V_g the code must reproduce chapter 10 trajectory by trajectory, and for an atom at rest the heating per photon is compared with its expansion in ω_z/Γ.

**What it will tell the experiment.** Whether 1064 nm, where the two levels shift in opposite directions, costs a measurable part of ⟨n⟩, an input to [Shorter lattice wavelength](26_shorter_lattice_wavelength.md). The test is the heating per scattered photon, by sideband thermometry with the probe off two-photon resonance, at two lattice depths: in energy per photon the recoil does not depend on the depth, while the heating by the excited state grows with it. It needs no change of the apparatus.
