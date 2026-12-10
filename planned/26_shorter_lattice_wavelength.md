# 26. Shorter lattice wavelength

[← All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [Planned chapters](README.md)

**The question.** A lattice between 820 and 900 nm, closer to the D lines than 1064 nm, gives a larger polarizability per unit power, a shorter period and a higher axial frequency at the same depth, at the cost of more scattering and larger differential light shifts. Where in this range, if anywhere, does the cloud cool better than at 1064 nm?

**The physics.** In a site of depth U and lattice wave number k_t, and in the two-level estimate of the scattering rate at the detuning Δ_t of the lattice from the line [1],

```math
\hbar\omega_z = 2\left(U E_r\right)^{1/2}, \qquad E_r = \frac{(\hbar k_t)^2}{2m}, \qquad \hbar\Gamma_\mathrm{sc} \simeq \frac{\Gamma}{|\Delta_t|}U. \qquad (P1)
```

At the same depth a shorter wavelength raises ω_z in proportion to k_t, so that η falls and the sidebands are better resolved against Γ ([chapter 0, Sect. 0.7](../00_theory/details/MOTION.md#07-the-trapped-atom-and-its-motional-sidebands)). Closer to the lines the polarizability grows, so less power gives the same depth, but the scattering per unit depth grows as 1/|Δ_t| ([Photon scattering from the lattice](15_lattice_scattering.md)). The Stark shift of the D1 line, which spreads the detuning across the core ([chapter 8](../08_cloud/details/MODEL.md#the-dressed-states-across-the-core)), and the push on the excited state ([Anti-trapped excited state](11_anti_trapped_excited_state.md)) depend on the polarizability of 5P₁/₂ at the new wavelength [2]. The dependence of the ground polarizability on F, which shifts the ground hyperfine interval by −0.67 kHz at 1064 nm ([Sect. 0.19](../00_theory/details/SUBLEVELS.md#019-the-light-shifts-of-the-lattice)), grows as the lattice approaches the lines and moves the two-photon resonance of the clock pair with the local depth. The fiber must also guide the new wavelength.

**The plan.** The base is the model completed in Part IV. The lattice is placed at a few wavelengths across the range, each both at 500 mW and at the power that gives the depth of 500 mW at 1064 nm. At each wavelength the polarizabilities of both levels, their dependence on F and the scattering rates are computed from the dipole matrix elements, and the settings are searched again from the optimum of the base. The search reports ⟨n⟩ after 10 ms against the wavelength, 1 − P₀, the fraction of atoms lost, the scattering rate and the power needed. At 1064 nm the computed polarizabilities must agree with the atomic data of the model ([chapter 3, Appendix F](../03_d1_manifold/details/APPENDIX.md#f-atomic-data)), and the code must reproduce the base.

**What it will tell the experiment.** Whether to change the lattice laser, at the cost of a new laser, of dichroic optics that separate the lattice from the 795 nm light at closer wavelengths, and of a fiber that guides both. The tests are the transmission of the fiber at the candidate wavelength, the axial trap frequency, and the heating and the hyperfine relaxation with the cooling light off.

## References

1. R. Grimm, M. Weidemüller, and Y. B. Ovchinnikov, Adv. At. Mol. Opt. Phys. **42**, 95 (2000).
2. F. Le Kien, P. Schneeweiss, and A. Rauschenbeutel, Eur. Phys. J. D **67**, 92 (2013).
