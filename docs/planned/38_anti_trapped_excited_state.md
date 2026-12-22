# 38. Anti-trapped excited state

[← All chapters](../../README.md#chapters) · [Index](../INDEX.md) · [Planned chapters](README.md)

**Research objective.** The lattice attracts the ground state and repels the excited state, while every chapter moves an excited atom in the potential of the ground state. How much does the true potential of the excited state heat the motion, and does it move the optimum of [chapter 10](../../chapters/10_trajectories/README.md)?

**Physical model.** At 1064 nm the polarizability of 5P₁/₂ is negative. The lattice lowers 5S₁/₂ by U and raises 5P₁/₂ by |α(5P₁/₂)/α(5S₁/₂)|U. These shifts are 11.19 and 20.10 MHz at the antinode on the axis ([Sect. T.19 of the theory](../../theory/d1_line.md#t19-the-light-shifts-of-the-lattice)). Across the core and the site,

```math
V_g(r, z) = -U p(r)\cos^2(k_t z), \qquad V_e(r, z) = +\left|\frac{\alpha(5P_{1/2})}{\alpha(5S_{1/2})}\right| U p(r)\cos^2(k_t z). \qquad (P1)
```

The model moves the excited atom in V_g, shifted by a constant. The D1 transition then has one frequency across the site. With Eq. (P1) this frequency varies across the site. That couples the excitation to the axial motion at second order in the displacement. An excited atom is pushed away from the antinode and from the fiber axis. Each scattered photon leaves the atom excited for about 1/Γ. This time is short against the axial period, since Γ exceeds ω_z by a factor of 19 ([Sect. T.1](../../theory/two_level_atom.md#t1-motivation)). The motion changes little per photon. Each of the 23 photons that an atom scatters in 10 ms at the optimum of chapter 10 contributes. The recoil adds η²⟨u²⟩ quanta per photon on average ([chapter 10](../../chapters/10_trajectories/README.md#quantum-jumps-recoil-and-survival)). How the heating by the excited state compares with it is not computed yet.

**Numerical protocol.** The base is chapter 10, the cloud at 200/30 µK followed as quantum trajectories along its radial orbits. The excited sublevels move in V_e, axially and radially. V_e binds nothing. The atom stays excited for only about 1/Γ, so the bound states of the site describe its motion. They are extended above the barrier until ⟨n⟩ no longer changes. The search starts at the optimum of chapter 10 and moves only on differences larger than the statistical error. It reports ⟨n⟩ after 10 ms and the population 1 − P₀ outside the axial ground level. It also reports the fraction of atoms lost, the radial energy gained and the tolerances. With V_e replaced by V_g the code must reproduce chapter 10 trajectory by trajectory. For an atom at rest the heating per photon is compared with its expansion in ω_z/Γ.

**Experimental decision.** Whether 1064 nm costs a measurable part of ⟨n⟩. At this wavelength the two levels shift in opposite directions. The answer is an input to [Shorter lattice wavelength](28_shorter_lattice_wavelength.md). The test is the heating per scattered photon at two lattice depths, by sideband thermometry with the probe off two-photon resonance. In energy per photon the recoil does not depend on the depth. The heating by the excited state grows with it. It needs no change of the apparatus.
