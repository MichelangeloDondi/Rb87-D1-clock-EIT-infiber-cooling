# Appendix 22. The trapping wavelength

<!-- begin nav -->
[← 21. The anti-trapped excited state](../21_anti_trapping/README.md) · [22. The trapping wavelength](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [23. The atomic density →](../23_density/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The polarizabilities](#a-the-polarizabilities) · [B. The photons scattered from the lattice](#b-the-photons-scattered-from-the-lattice) · [C. Two unequal beams](#c-two-unequal-beams) · [References](#references)
<!-- end contents -->

## A. The polarizabilities

The scalar and the tensor polarizability of a level v of angular momentum J are sums over the levels k that a dipole transition reaches. In atomic units, for light of the angular frequency ω,

```math
\alpha_0 = \frac{2}{3(2J+1)} \sum_k \frac{E_k |\langle k||D||v\rangle|^2}{E_k^2 - \omega^2}, \qquad \alpha_2 = \frac{2}{3(2J+1)} \sum_k t_k \frac{E_k |\langle k||D||v\rangle|^2}{E_k^2 - \omega^2}, \qquad (A1)
```

with E_k the energy of k above v. For J = 3/2 the factor t_k is −1, 4/5 and −1/5 when k has the angular momentum 1/2, 3/2 and 5/2. The matrix elements, the core and the tail of the sum are those of [1]. The energies are those of the NIST Atomic Spectra Database. The tail is given at zero frequency, and it is scaled as a single level at 21,000 cm⁻¹.

<!-- begin terms -->
| Level | Term | 1064 nm | 852 nm |
|---|---|---|---|
| 5S₁/₂ | 5P₁/₂ | 235 | 803 |
| 5S₁/₂ | 5P₃/₂ | 441 | 1264 |
| 5S₁/₂ | all others | 11 | 11 |
| 5S₁/₂ | **sum** | 687 | 2078 |
| 5P₁/₂ | 5S₁/₂ | −235 | −803 |
| 5P₁/₂ | 4D₃/₂ | −761 | −351 |
| 5P₁/₂ | 6S₁/₂ | −303 | −118 |
| 5P₁/₂ | all others | 66 | 106 |
| 5P₁/₂ | **sum** | −1234 | −1167 |
| 5P₃/₂ | 5S₁/₂ | −221 | −632 |
| 5P₃/₂ | 4D₅/₂ | −622 | −299 |
| 5P₃/₂ | 4D₃/₂ | −70 | −34 |
| 5P₃/₂ | 6S₁/₂ | −281 | −116 |
| 5P₃/₂ | all others | 74 | 130 |
| 5P₃/₂ | **sum** | −1120 | −950 |
| 5P₃/₂ | **tensor** | 550 | 745 |
<!-- end terms -->

*Table 22.1. The largest terms of Eq. (A1) for the scalar polarizabilities, in atomic units, and the tensor polarizability of 5P₃/₂.*

Toward the D lines the terms of 5S and 5P grow in both levels. The terms of 4D and 6S, whose transitions from 5P lie between 1324 and 1529 nm, shrink. The polarizability of the ground level therefore grows more than those of the excited ones.

## B. The photons scattered from the lattice

An atom in 5S₁/₂ turns a photon of the polarization **e** into one of **e**′ with the amplitude

```math
a_\mathrm{s} (\mathbf{e}'^* \cdot \mathbf{e}) + i a_\mathrm{v} (\mathbf{e}'^* \times \mathbf{e}) \cdot \boldsymbol{\sigma}. \qquad (A2)
```

The first part keeps the internal state. The second one acts on the spin of the electron and can change the hyperfine level. With d₁ and d₂ the reduced dipoles of the D1 and the D2 line, and away from the counter-rotating terms,

```math
a_\mathrm{s} \propto \frac{d_1^2}{\Delta_1} + \frac{d_2^2}{\Delta_2}, \qquad a_\mathrm{v} \propto \frac{d_1^2}{\Delta_1} - \frac{d_2^2}{2\Delta_2}, \qquad (A3)
```

where Δ₁ and Δ₂ are the detunings of the lattice from the two lines. The rate is proportional to $`a_\mathrm{s}^2 + 2a_\mathrm{v}^2`$. Since d₂² ≃ 2d₁², the second part measures the fine structure against the detuning.

## C. Two unequal beams

Two beams of the intensities I₁ and I₂ interfere to

```math
I(z) = I_1 + I_2 + 2\sqrt{I_1 I_2} \cos(2k_\mathrm{t}z). \qquad (A4)
```

With the same total power, and with $`c = 2(I_1 I_2)^{1/2}/(I_1 + I_2)`$, the wells along the fiber are c times as deep as those of equal beams. The light at the antinode is (1 + c)/2 times as strong. The axial frequency is proportional to $`c^{1/2}`$. For nearly equal beams it then falls by the fraction (1 − c)/2, as the light shift of the line at the antinode does.

## References

1. B. Arora and B. K. Sahoo, Phys. Rev. A **86**, 033416 (2012).
