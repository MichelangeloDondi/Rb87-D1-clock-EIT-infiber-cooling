# Chapter 11 validation

<!-- begin nav -->
[← 10. Quantum trajectories](../10_trajectories/README.md) · [11. The D2 line](README.md) · [All chapters](../README.md#chapters) · [Index](../INDEX.md) · [12. Optical pumping with an additional laser →](../12_pump_laser/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The numerical parameters at the optima](#a-the-numerical-parameters-at-the-optima) · [B. The searches](#b-the-searches) · [C. The polarizabilities of 5P₃/₂](#c-the-polarizabilities-of-5p₃₂) · [D. The cloud](#d-the-cloud) · [Reproduction](#reproduction) · [References](#references)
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

All these searches hold f_A < 0. The opposite sign brings the F = 1 repumper near F = 1 → F′ = 1, where it would pump |1,0⟩, and the F = 2 repumper near F′ = 3. Of <!--v:mirrored_count-->16<!--/v--> searches with f_A > 0 the best ends at ⟨n⟩ = <!--v:mirrored_best-->3.1 × 10⁻²<!--/v-->.

## C. The polarizabilities of 5P₃/₂

The scalar and the tensor polarizability at 1064 nm come from a sum over states ([`core/constants.py`](../core/constants.py)). Moving either by its standard deviation changes ⟨n⟩ at the two optima by at most <!--v:atomic_sd-->0.3<!--/v--> percent. The ratios of the light shifts measured in a deep trap at 1064 nm [1] give slightly different values. With them ⟨n⟩ changes by at most <!--v:atomic_held-->1.8<!--/v--> percent at the same tones, and by at most <!--v:atomic_set-->0.6<!--/v--> percent with the tones set again.

## D. The cloud

The searches of the cloud use the model of chapter 9 with fewer radii, fewer axial levels and the quick evolution. On stored settings of the D1 line this version keeps the order of the points and the same minimum. The two best ends of the searches in each region of the field are followed with quantum trajectories. Up to two rounds of steps then move the better one, and a round moves it when a step lowers ⟨n⟩ by more than its standard error. On the D2 line the trajectories hold the whole tensor light shift, on 16 axial levels, and they also start from the optima on the axis. The final clouds of Table 11.5 hold 20,000 trajectories with a time step of 2 µs. On the D1 line they give ⟨n⟩ = <!--v:cloud_d1-->(1.70 ± 0.07) × 10⁻²<!--/v-->, against <!--v:cloud_ch10-->1.75 × 10⁻²<!--/v--> with the numerical parameters of chapter 10. Table V11.3 tests these numerical parameters on the D2 line, on the same 2,200 atoms.

| Model | Finer parameters | Change of ⟨n⟩ between 7 and 10 ms |
|---|---|---|
| Block model | those of chapter 10: 128 radii, 32 levels, a step of 1 µs | <!--v:cloud_numerics-->−6 ± 4<!--/v--> percent |
| Whole tensor light shift, at high field | 60 radii, 20 levels, a step of 1 µs | <!--v:cloud_finer-->−4 ± 5<!--/v--> percent |

*Table V11.3. The numerical parameters of the cloud on the D2 line. The change is the paired difference, with its standard error.*

The trajectories with the whole tensor term step the ground amplitudes alone ([Appendix D](APPENDIX.md#d-trajectories-with-the-whole-tensor-light-shift)). For atoms at rest they follow the master equation of the coherent model. In the moving cloud they give the same mean as trajectories of the whole state within the statistical error ([`core/test_ensemble.py`](../core/test_ensemble.py)).

## Reproduction

```bash
cd 11_d2_line
python run.py      # results/*.json, below 0.6 GB per process, needs the results of chapters 7 and 10
python plots.py    # images/ and the generated tables and numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

Each part of a stage is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository. A stage runs alone by its name, for example `python run.py cloud_final`.

## References

1. A. Neuzner, M. Körber, S. Dürr, G. Rempe, and S. Ritter, Phys. Rev. A **92**, 053842 (2015).
