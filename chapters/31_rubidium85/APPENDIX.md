# Appendix 31. Data and settings

<!-- begin nav -->
[← 30. Raman thermometry in impure light](../30_thermometry_claims/README.md) · [31. ⁸⁵Rb in the same lattice](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [32. Light with free tones →](../32_free_tones/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The atom in the model](#a-the-atom-in-the-model) · [B. The settings](#b-the-settings) · [References](#references)
<!-- end contents -->

## A. The atom in the model

The model of the other chapters diagonalizes the hyperfine, Zeeman and lattice Stark terms in the product states of the electron and the nucleus. Only the nuclear spin and the constants change for ⁸⁵Rb. `config.ISOTOPE` selects them. The polarizabilities and the linewidths are those of ⁸⁷Rb.

*__Table 31.1. The data of both isotopes__ [1, 2]. The intervals follow from the constants.*

<!-- begin data -->
| Quantity | ⁸⁷Rb | ⁸⁵Rb |
|---|---|---|
| nuclear spin I | 3/2 | 5/2 |
| interval of the ground level (MHz) | 6834.68 | 3035.73 |
| interval of 5P₁/₂ (MHz) | 816.66 | 361.58 |
| intervals of 5P₃/₂ (MHz) | 72.22, 156.94, 266.65 | 29.37, 63.40, 120.64 |
| ground sublevels | 8 | 12 |
| Λ systems of the clock scheme | 2 | 4 |
| field of the clock pair (G) | 3.229 | 0.357 |
| curvature of its frequency (Hz/G²) | 431 | 1150 |
<!-- end data -->

## B. The settings

*__Table 31.2. The settings of the clouds of ⁸⁵Rb.__ The angle is that of the field from the fiber.*

<!-- begin settings -->
| Setting | D1, clock pair | D1, end pair | D1, stretched pair | D2, stretched pair | D2, stretched pair without the weak line |
|---|---|---|---|---|---|
| magnetic field B | 0.016 G | −0.014 G | −50 G | −50 G | −50 G |
| angle of the field from the fiber | 0° | 0° | 8° | 18° | 18° |
| detuning of the pair Δ/2π | 41 MHz | 64 MHz | 39 MHz | 24 MHz | 24 MHz |
| probe ratio Ω_p/Ω_c | 0.106 | 0.084 | 0.143 | 0.076 | 0.075 |
| offset of the narrow resonance ε/2π | +94 kHz | +65 kHz | +100 kHz | +68 kHz | +68 kHz |
| two-photon detuning δ_eff/2π | +30 kHz | −9 kHz | −40 kHz | −52 kHz | −52 kHz |
| shift of the returned light f_A | −619 MHz | −619 MHz | −400 MHz | −400 MHz | −400 MHz |
| detuning of the pump or the weak line | – | 0 MHz | +49 MHz | −20 MHz | – |
| its reduced Rabi frequency | – | 0.27 MHz | 0.30 MHz | 0.14 MHz | – |
<!-- end settings -->

## References

1. D. A. Steck, *Rubidium 85 D Line Data*, revision 2.3.4 (2025), available online at https://steck.us/alkalidata.
2. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), available online at https://steck.us/alkalidata.
