# 31. Shorter lattice wavelength

[← All chapters](../../README.md#chapters) · [Index](../INDEX.md) · [Planned chapters](README.md)

## Research objective

A lattice between 820 and 900 nm lies closer to the D lines than 1064 nm. It gives a larger polarizability per unit power, a shorter period and a higher axial frequency at the same depth. The cost is more scattering and larger differential light shifts. Where in this range does the cloud cool better than at 1064 nm, if anywhere?

## Physical model

In a site of depth U and lattice wave number k_t, and in the two-level estimate of the scattering rate at the detuning Δ_t of the lattice from the line [1],

```math
\hbar\omega_z = 2\left(U E_r\right)^{1/2}, \qquad E_r = \frac{(\hbar k_t)^2}{2m}, \qquad \hbar\Gamma_\mathrm{sc} \simeq \frac{\Gamma}{|\Delta_t|}U. \qquad (P1)
```

At the same depth a shorter wavelength raises ω_z in proportion to k_t. Then η falls and the sidebands are better resolved against Γ ([Sect. T.7 of the theory](../../theory/motion.md#t7-the-trapped-atom-and-its-motional-sidebands)). Closer to the lines the polarizability grows, so less power gives the same depth. However, the scattering per unit depth grows as 1/|Δ_t| ([Photon scattering from the lattice](24_lattice_scattering.md)). Two effects depend on the polarizability of 5P₁/₂ at the new wavelength [2]. One is the Stark shift of the D1 line, which spreads the detuning across the core ([chapter 8](../../chapters/08_cloud/README.md#the-dressed-states-across-the-core)). The other is the push on the excited state ([Anti-trapped excited state](../../chapters/21_anti_trapping/README.md)). The ground polarizability depends on F. This dependence shifts the ground hyperfine interval by −0.67 kHz at 1064 nm ([Sect. T.19](../../theory/d1_line.md#t19-the-light-shifts-of-the-lattice)). It grows as the lattice approaches the lines. It moves the two-photon resonance of the clock pair with the local depth. The fiber must also guide the new wavelength.

## Numerical protocol

The base is the model of Part IV. The lattice is placed at a few wavelengths across the range. Each is used both at 500 mW and at the power that gives the depth of 500 mW at 1064 nm. At each wavelength the polarizabilities of both levels, their dependence on F and the scattering rates are computed from the dipole matrix elements. The settings are searched again from the optimum of the base. The search reports ⟨n⟩ after 10 ms against the wavelength and 1 − P₀. It also reports the fraction of atoms lost, the scattering rate and the power needed. At 1064 nm the computed polarizabilities must agree with the atomic data of the model ([Appendix F of chapter 3](../../chapters/03_d1_manifold/APPENDIX.md#f-atomic-data)). The code must also reproduce the base.

## Experimental decision

Whether to change the lattice laser. The cost is a new laser, dichroic optics that separate the lattice from the 795 nm light at closer wavelengths, and a fiber that guides both. The tests are the transmission of the fiber at the candidate wavelength and the axial trap frequency. They also include the heating and the hyperfine relaxation with the cooling light off.

## References

1. R. Grimm, M. Weidemüller, and Y. B. Ovchinnikov, Adv. At. Mol. Opt. Phys. **42**, 95 (2000).
2. F. Le Kien, P. Schneeweiss, and A. Rauschenbeutel, Eur. Phys. J. D **67**, 92 (2013).
