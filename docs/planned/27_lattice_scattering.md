# 27. Photon scattering from the lattice

[← All chapters](../../README.md#chapters) · [Index](../INDEX.md) · [Planned chapters](README.md)

## Research objective

The atoms also scatter photons of the 1064 nm lattice, which the model omits. How much do the lattice photons heat the axial motion and empty the clock pair in 10 ms at 500 mW per lattice beam? Could they set the floor of ⟨n⟩?

## Physical model

In a far-detuned trap the scattering rate is proportional to the depth. For a two-level atom [1],

```math
\hbar\Gamma_\mathrm{sc} = \frac{\Gamma}{|\Delta_t|}U, \qquad (P1)
```

with Γ_sc the scattering rate of [Eq. (T.3)](../../theory/two_level_atom.md#t2-the-driven-two-level-atom) and Δ_t the detuning of the lattice from the line. Most lattice photons are Rayleigh photons. They leave the sublevel unchanged and heat by their recoil. The absorbed photon kicks the atom by ħk_t along the axis and the emitted one along its dipole pattern. The Lamb–Dicke parameter is smaller than η by the ratio of the wavelengths. A Raman photon changes the sublevel and empties the clock pair. Far from both D lines its amplitudes through 5P₁/₂ and 5P₃/₂ nearly cancel, which makes it much rarer. A Rayleigh photon scattered by the dark state, a superposition of |1,−1⟩ and |2,+1⟩, leaves it nearly intact. Both states scatter with nearly the same amplitude. The small difference shifts the ground hyperfine interval by −0.67 kHz at the antinode ([Sect. T.19 of the theory](../../theory/d1_line.md#t19-the-light-shifts-of-the-lattice)).

## Numerical protocol

The base is [chapter 10](../../chapters/10_trajectories/README.md). Rayleigh and Raman scattering enter the trajectories as jumps at the local intensity. The rates come from the dipole matrix elements that give the depth. Each Rayleigh jump carries the kicks of both photons. The search starts at the optimum of chapter 10 and moves only on differences larger than the statistical error. It reports ⟨n⟩ after 10 ms and 1 − P₀. It also reports the fraction outside the clock pair and the fraction of atoms lost. With the cooling light off it reports the heating rate and the rate at which atoms leave F = 1. For a single line the rates must reduce to Eq. (P1). Without the lattice scattering the code must reproduce chapter 10 trajectory by trajectory.

## Experimental decision

Whether 500 mW per beam leaves the cooling free of the lattice. Also the margin left for [Lattice power](../../chapters/16_light_powers/README.md) and [Shorter lattice wavelength](../../chapters/22_trapping_wavelength/README.md), since the rate grows with the intensity and as the lattice approaches the lines. The test uses atoms prepared in F = 1 and held with the cooling light off. It reads their heating by sideband thermometry and the population that appears in F = 2, over times long against 10 ms. It needs no change of the apparatus.

## References

1. R. Grimm, M. Weidemüller, and Y. B. Ovchinnikov, Adv. At. Mol. Opt. Phys. **42**, 95 (2000).
