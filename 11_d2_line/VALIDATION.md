# Chapter 11 validation

<!-- begin nav -->
[← 10. Quantum trajectories](../10_trajectories/README.md) · [11. The D2 line](README.md) · [All chapters](../README.md#chapters) · [Index](../INDEX.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The numerical parameters at the optima](#a-the-numerical-parameters-at-the-optima) · [B. The searches](#b-the-searches) · [C. The polarizabilities of 5P₃/₂](#c-the-polarizabilities-of-5p₃₂) · [References](#references)
<!-- end contents -->

## A. The numerical parameters at the optima

Table V11.1 compares the quick evolution of [appendix C](APPENDIX.md#c-the-evolution-in-few-solves) with the evolution of chapter 7 on all the bound levels. It also compares the coherent model with the block model, with the tensor light shift kept diagonal in both.

<!-- begin numerics -->
| case | D1, near zero field | D1, high field | D2, near zero field | D2, high field |
|---|---|---|---|---|
| evolution of chapter 7, all levels | 5.17 × 10⁻³ | 8.19 × 10⁻³ | 1.82 × 10⁻² | 1.63 × 10⁻² |
| quick, 28 levels | 5.20 × 10⁻³ | 7.85 × 10⁻³ | 1.82 × 10⁻² | 1.60 × 10⁻² |
| quick, 28 levels, order 8 | 5.23 × 10⁻³ | 7.68 × 10⁻³ | 1.82 × 10⁻² | 1.61 × 10⁻² |
| quick, 16 levels, 4 nodes | 5.17 × 10⁻³ | 7.77 × 10⁻³ | 1.80 × 10⁻² | 1.60 × 10⁻² |
| quick, 12 levels, 4 nodes | 5.15 × 10⁻³ | 7.66 × 10⁻³ | 1.80 × 10⁻² | 1.59 × 10⁻² |
| coherent model, 12 levels, 4 nodes | 5.16 × 10⁻³ | 7.62 × 10⁻³ | 1.80 × 10⁻² | 1.59 × 10⁻² |
| full tensor, 12 levels, 4 nodes |  |  | 2.45 × 10⁻² | 1.63 × 10⁻² |
| full tensor, 16 levels, 4 nodes |  |  | 2.45 × 10⁻² | 1.63 × 10⁻² |
<!-- end numerics -->

*Table V11.1. ⟨n⟩ after 10 ms at the two optima of each line for each choice of the numerical parameters.*

The quick evolution on 28 levels stays within <!--v:v_quick-->4.2<!--/v--> percent of the evolution of chapter 7, and on 16 levels within <!--v:v_quick16-->5.2<!--/v--> percent. The coherent model agrees with the block model within <!--v:v_coherent-->0.5<!--/v--> percent. With the full tensor term the step from 12 to 16 levels changes ⟨n⟩ by at most <!--v:v_tensor-->0.1<!--/v--> percent.

## B. The searches

At each field of Fig. 11.2 two searches start from the optimum near zero field and from that at high field. A third starts from the settings of the better neighboring field. On the D1 line the first two end within 5 percent of each other at <!--v:agree_d1-->40<!--/v--> of the <!--v:fields-->44<!--/v--> fields, and on the D2 line at <!--v:agree_d2-->7<!--/v-->. Where they differ, the figure keeps the lower value. A point of Fig. 11.2 is therefore the best cooling found, an upper bound of the lowest ⟨n⟩ at that field. These searches hold 16 axial levels, and the values are computed on all of them. All the levels raise ⟨n⟩ by at most <!--v:levels_d2-->8<!--/v--> percent on the D2 line and by up to <!--v:levels_d1-->28<!--/v--> percent on the D1 line at high field, where a few hot atoms sit high in the lattice.

The optima of Table 11.2 come from a last search with every setting free. On the D1 line it holds 28 axial levels, and the values are those of the evolution of chapter 7 on all of them. On the D2 line it holds the full tensor light shift on 12 levels, and the values are computed on 28.

A search can end in a minimum that is not the lowest. Table V11.2 therefore starts <!--v:random_starts-->12<!--/v--> more searches in each range of the field from random settings, in the block model on 16 levels.

<!-- begin random -->
| line, field | lowest point of the sweep | lowest random search | random searches within 10 percent of the lowest | their fields |
|---|---|---|---|---|
| D1, 0 to 8 G | 5.2 × 10⁻³ | 5.4 × 10⁻³ | 1 of 12 | 62 mG |
| D1, 8 to 50 G | 6.9 × 10⁻³ | 6.6 × 10⁻³ | 11 of 12 | 26 G to 50 G |
| D2, 0 to 8 G | 1.8 × 10⁻² | 1.9 × 10⁻² | 1 of 12 | 56 mG |
| D2, 8 to 33 G | 1.6 × 10⁻² | 1.7 × 10⁻² | 1 of 12 | 24 G |
| D2, 33 to 50 G | 1.7 × 10⁻² | 1.7 × 10⁻² | 3 of 12 | 43 G to 48 G |
<!-- end random -->

*Table V11.2. The ends of the searches from random settings, against the lowest point of the sweep in the same range and the same model.*

No random search ends more than <!--v:random_below-->4<!--/v--> percent below the sweep. In the range from zero to 8 G one search in twelve finds the narrow minimum near 60 mG on each line. The others stop beside it, at zero field or at the upper end.

## C. The polarizabilities of 5P₃/₂

The scalar and the tensor polarizability at 1064 nm come from a sum over states ([`core/constants.py`](../core/constants.py)). Moving either by its standard deviation changes ⟨n⟩ at the two optima by at most <!--v:atomic_sd-->0.3<!--/v--> percent. The ratios of the light shifts measured in a deep trap at 1064 nm [1] give slightly different values. With them ⟨n⟩ changes by at most <!--v:atomic_held-->1.8<!--/v--> percent at the same tones, and by at most <!--v:atomic_set-->0.6<!--/v--> percent with the tones set again.

## References

1. A. Neuzner, M. Körber, S. Dürr, G. Rempe, and S. Ritter, Phys. Rev. A **92**, 053842 (2015).
