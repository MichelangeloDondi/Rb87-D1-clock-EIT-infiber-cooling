# Appendix 46. Data and settings

<!-- begin nav -->
[← 45. Raman pulses with the light of the lattice](../45_lattice_light/README.md) · [46. Cesium in the same lattice](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [47. Launch of the light into the fiber →](../47_launch/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The atom in the model](#a-the-atom-in-the-model) · [B. The lattice](#b-the-lattice) · [C. The collisions](#c-the-collisions) · [D. The settings](#d-the-settings) · [References](#references)
<!-- end contents -->

## A. The atom in the model

The model diagonalizes the hyperfine, Zeeman and lattice Stark terms in the product states of the electron and the nucleus, as for rubidium. `config.ISOTOPE` selects the nuclear spin and the constants of cesium [1].

*__Table 46.1. The data of both atoms.__ The intervals follow from the constants. The lattice has 0.5 W in each beam at 1064 nm.*

<!-- begin data -->
| Quantity | ⁸⁷Rb | ¹³³Cs |
|---|---|---|
| nuclear spin I | 3/2 | 7/2 |
| interval of the ground level (MHz) | 6834.68 | 9192.63 |
| interval of the upper level of the D1 line (MHz) | 816.66 | 1167.68 |
| intervals of the upper level of the D2 line (MHz) | 72.22, 156.94, 266.65 | 151.22, 201.29, 251.09 |
| natural linewidths of the D1 and D2 lines (MHz) | 5.750, 6.067 | 4.575, 5.234 |
| ground sublevels | 8 | 16 |
| field of the clock pair (G) | 3.229 | 1.393 |
| depth of the lattice of 0.5 W (µK) | 537 | 909 |
| its axial frequency (kHz) | 301 | 317 |
| shift of the D1 and D2 lines over the depth | 2.80, 2.63 | 1.36, 1.04 |
| lattice photons that an atom scatters in a second | 1.9 | 5.7 |
<!-- end data -->

## B. The lattice

The polarizabilities are sums over the levels that 6S and 6P reach, with the published matrix elements of Le Kien et al. [2] for 6S₁/₂ and 6P₃/₂ and of Arora et al. [3] for 6P₁/₂. At 1064 nm they are 1164, −414 and −43 atomic units for 6S₁/₂, 6P₁/₂ and 6P₃/₂, with a tensor part of 528 for 6P₃/₂. For ⁸⁷Rb the first value is 687.

The two ground levels shift by slightly different amounts, as in [chapter 40](../40_uses/README.md). The measured shift of the clock transition in a static field [4] sets this difference for cesium.

## C. The collisions

The cross section follows from the van der Waals potential with C₆ = 6860 atomic units and the triplet scattering length of 2440 a₀ [5, 6], by the method of [chapter 23](../23_density/APPENDIX.md). The s wave comes close to the unitarity limit below 20 µK and vanishes near 230 µK, a Ramsauer–Townsend minimum. The d wave gives most of the cross section there. The cross section is <!--v:sigma_20-->4.0<!--/v--> × 10⁻³ µm² at 20 µK and <!--v:sigma_200-->8.9<!--/v--> × 10⁻⁵ µm² at 200 µK.

An atom of the cloud meets one partner <!--v:met-->6.6<!--/v--> times per second. A collision leaves an atom of n = 0 with <!--v:quanta-->1.0<!--/v--> axial quanta on average.

Changes of the spin in a collision are left out. The atoms of the stretched pair spend most of their time in |3,+3⟩, the lowest sublevel, whose spin cannot relax. Those of the end pair are in |3,−3⟩. Its rate coefficient is about 10⁻¹² cm³/s in calculations, and 2 × 10⁻¹² cm³/s were measured at 139 G [7]. One partner has a mean density of <!--v:density-->5.4<!--/v--> × 10¹⁰ cm⁻³ at the atom. With 14 partners <!--v:relaxed_lo-->0.8<!--/v--> to <!--v:relaxed_hi-->1.5<!--/v--> percent of the atoms of this pair then change their sublevel within 10 ms.

## D. The settings

*__Table 46.2. The settings of the clouds of cesium in pure light.__ The pump of the end pair is σ⁻ light on F = 3, and that of the stretched pair σ⁺ light. The repumper acts on F = 4. A reduced Rabi frequency is that of a transition with a Clebsch–Gordan coefficient of one.*

<!-- begin settings -->
| Setting | D1, stretched pair | D1, end pair | D2, stretched pair | D2, end pair |
|---|---|---|---|---|
| detuning of the pair Δ/2π | 67 MHz | 74 MHz | 41 MHz | 49 MHz |
| probe ratio Ω_p/Ω_c | 0.059 | 0.072 | 0.058 | 0.067 |
| offset of the narrow resonance ε/2π | +58 kHz | +31 kHz | +29 kHz | +31 kHz |
| two-photon detuning δ_eff/2π | +46 kHz | +21 kHz | +21 kHz | +20 kHz |
| magnetic field B | −23.7 G | −3.6 G | −50.0 G | 10.5 G |
| detuning of the pump | −7 MHz | −8 MHz | −92 MHz | −6 MHz |
| its reduced Rabi frequency | 1.9 MHz | 3.5 MHz | 0.6 MHz | 1.0 MHz |
| detuning of the repumper | −198 MHz | −200 MHz | −5 MHz | −82 MHz |
| its reduced Rabi frequency | 10.5 MHz | 17.7 MHz | 3.6 MHz | 13.0 MHz |
| detuning of the further tone | −692 MHz | −615 MHz | – | – |
| its reduced Rabi frequency | 33 MHz | 54 MHz | – | – |
<!-- end settings -->

## References

1. D. A. Steck, *Cesium D Line Data*, revision 2.3.4 (2025), available online at https://steck.us/alkalidata.
2. F. Le Kien, P. Schneeweiss, and A. Rauschenbeutel, Eur. Phys. J. D **67**, 92 (2013).
3. B. Arora, M. S. Safronova, and C. W. Clark, Phys. Rev. A **76**, 052509 (2007).
4. E. Simon, P. Laurent, and A. Clairon, Phys. Rev. A **57**, 436 (1998).
5. C. Chin, V. Vuletić, A. J. Kerman, and S. Chu, Phys. Rev. Lett. **85**, 2717 (2000).
6. P. J. Leo, C. J. Williams, and P. S. Julienne, Phys. Rev. Lett. **85**, 2721 (2000).
7. M. D. Frye, B. C. Yang, and J. M. Hutson, Phys. Rev. A **100**, 022702 (2019).
