# 15. Photon scattering from the lattice

[← All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [Planned chapters](README.md)

**The question.** The atoms also scatter photons of the 1064 nm lattice, which the model omits. How much do the lattice photons heat the axial motion and empty the clock pair in 10 ms at 500 mW per lattice beam, and could they set the floor of ⟨n⟩?

**The physics.** In a far-detuned trap the scattering rate is proportional to the depth. For a two-level atom [1],

```math
\hbar\Gamma_\mathrm{sc} = \frac{\Gamma}{|\Delta_t|}U, \qquad (P1)
```

with Γ_sc the scattering rate of [Eq. (0.3)](../00_theory/details/MODEL.md#02-the-driven-two-level-atom) and Δ_t the detuning of the lattice from the line. Most lattice photons are Rayleigh photons, which leave the sublevel unchanged and heat by their recoil: the absorbed photon kicks the atom by ħk_t along the axis and the emitted one along its dipole pattern, with a Lamb–Dicke parameter smaller than η by the ratio of the wavelengths. A Raman photon changes the sublevel and empties the clock pair, but far from both D lines its amplitudes through 5P₁/₂ and 5P₃/₂ nearly cancel, which makes it much rarer. A Rayleigh photon scattered by the dark state, a superposition of |1,−1⟩ and |2,+1⟩, leaves it nearly intact, because both states scatter with nearly the same amplitude, the small difference being the one that shifts the ground hyperfine interval by −0.67 kHz at the antinode ([chapter 0, Sect. 0.19](../00_theory/details/SUBLEVELS.md#019-the-light-shifts-of-the-lattice)).

**The plan.** The base is [chapter 10](../10_trajectories/README.md). Rayleigh and Raman scattering enter the trajectories as jumps at the local intensity, at rates from the dipole matrix elements that give the depth, each Rayleigh jump with the kicks of both photons. The search starts at the optimum of chapter 10, moves only on differences larger than the statistical error, and reports ⟨n⟩ after 10 ms, 1 − P₀, the fraction outside the clock pair and the fraction of atoms lost, and, with the cooling light off, the heating rate and the rate at which atoms leave F = 1. For a single line the rates must reduce to Eq. (P1), and without the lattice scattering the code must reproduce chapter 10 trajectory by trajectory.

**What it will tell the experiment.** Whether 500 mW per beam leaves the cooling free of the lattice, and the margin left for [Lattice of 1 W per beam](24_lattice_1w.md) and [Shorter lattice wavelength](26_shorter_lattice_wavelength.md), since the rate grows with the intensity and as the lattice approaches the lines. The test uses atoms prepared in F = 1 and held with the cooling light off: their heating, by sideband thermometry, and the population that appears in F = 2, over times long against 10 ms. It needs no change of the apparatus.

## References

1. R. Grimm, M. Weidemüller, and Y. B. Ovchinnikov, Adv. At. Mol. Opt. Phys. **42**, 95 (2000).
