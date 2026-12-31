# Chapter 11 validation

<!-- begin nav -->
[← 10. Quantum trajectories](../10_trajectories/README.md) · [11. The D2 line](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [12. Optical pumping with an additional laser →](../12_pump_laser/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The numerical parameters at the optima](#a-the-numerical-parameters-at-the-optima) · [B. The searches](#b-the-searches) · [C. The polarizabilities of 5P₃/₂](#c-the-polarizabilities-of-5p₃₂) · [D. The cloud](#d-the-cloud) · [E. Fields beyond 50 G](#e-fields-beyond-50-g) · [Reproduction](#reproduction) · [References](#references)
<!-- end contents -->

## A. The numerical parameters at the optima

Fig. V11.1 compares the quick evolution of [appendix C](APPENDIX.md#c-the-evolution-in-few-solves) with the evolution of chapter 7 on all the bound levels. It also compares the coherent model with the block model, with the tensor light shift kept diagonal in both.

![The difference of the mean occupation at the optima for other numerical parameters](images/figV1_numerics.png)

*__Fig. V11.1. The numerical parameters on the axis.__ ⟨n⟩ after 10 ms at the two optima of each line, as the difference from the evolution of chapter 7 on all the levels.*

The quick evolution on 28 levels stays within <!--v:v_quick-->4.2<!--/v--> percent of the evolution of chapter 7, and on 16 levels within <!--v:v_quick16-->5.2<!--/v--> percent. The coherent model agrees with the block model within <!--v:v_coherent-->0.5<!--/v--> percent. With the full tensor term the step from 12 to 16 levels changes ⟨n⟩ by at most <!--v:v_tensor-->0.2<!--/v--> percent.

## B. The searches

At each field of Fig. 11.2 two searches start from the optimum near zero field and from that at high field. A third starts from the settings of the better neighboring field. On the D1 line the first two end within 5 percent of each other at <!--v:agree_d1-->40<!--/v--> of the <!--v:fields-->62<!--/v--> fields, and on the D2 line at <!--v:agree_d2-->7<!--/v-->. Where they differ, the figure keeps the lower value. A point of Fig. 11.2 is therefore the best cooling found, an upper bound of the lowest ⟨n⟩ at that field. These searches hold 16 axial levels, and the values are computed on all of them. All the levels raise ⟨n⟩ by at most <!--v:levels_d2-->8<!--/v--> percent on the D2 line and by up to <!--v:levels_d1-->28<!--/v--> percent on the D1 line at high field, where a few hot atoms sit high in the lattice.

The optima of Table 11.1 come from a last search with every setting free. On the D1 line it holds 28 axial levels, and the values are those of the evolution of chapter 7 on all of them. On the D2 line it holds the full tensor light shift on 12 levels, and the values are computed on 28.

A search can end in a minimum that is not the lowest. The chapter therefore starts <!--v:random_starts-->12<!--/v--> more searches in each range of the field from random settings, in the block model on 16 levels.

![The ends of the searches from random settings against the sweep of the field](images/figV2_random.png)

*__Fig. V11.2. The searches from random settings.__ The line is the lowest ⟨n⟩ that the sweep finds at each field, and the circles are the ends of the random searches in the same model. (a) The D1 line. (b) The D2 line.*

No random search ends more than <!--v:random_below-->4<!--/v--> percent below the sweep. From zero to 8 G one search in twelve finds the narrow minimum near 60 mG on each line.

All these searches hold f_A < 0. The opposite sign brings the F = 1 repumper near F = 1 → F′ = 1, where it would pump |1,0⟩, and the F = 2 repumper near F′ = 3. Of <!--v:mirrored_count-->16<!--/v--> searches with f_A > 0 the best reaches ⟨n⟩ = <!--v:mirrored_best-->3.1 × 10⁻²<!--/v-->.

## C. The polarizabilities of 5P₃/₂

The scalar and the tensor polarizability at 1064 nm come from a sum over states ([`core/constants.py`](../../core/constants.py)). Moving either by its standard deviation changes ⟨n⟩ at the two optima by at most <!--v:atomic_sd-->0.3<!--/v--> percent. The ratios of the light shifts measured in a deep trap at 1064 nm [1] give slightly different values. With them ⟨n⟩ changes by at most <!--v:atomic_held-->2.1<!--/v--> percent at the same tones, and by at most <!--v:atomic_set-->1<!--/v--> percent with the tones set again.

## D. The cloud

The searches of the cloud use the model of chapter 9 with fewer radii, fewer axial levels and the quick evolution. The best ends in each region of the field are followed with quantum trajectories, and rounds of steps move the one with the lower ⟨n⟩. On the D2 line the trajectories hold the whole tensor light shift.

![The mean occupation of the D2 cloud near zero field over the settings with which its search begins](images/figV3_low.png)

*__Fig. V11.3. The search of the D2 cloud near zero field.__ ⟨n⟩ at 24 settings around the optimum of one atom on the axis, with 600 trajectories each and the whole tensor light shift, at (a) 64 mG and (b) 100 mG. These clouds add the scattering paths as rates. The gray line is the final cloud, which adds their amplitudes.*

Near zero field the D2 line has a search of its own with that term (Fig. V11.3). Two rounds of steps lead on from its lowest point, with 1,100 trajectories each. The second finds no point that lies lower by more than its statistical error. On the D1 line the final cloud gives ⟨n⟩ = <!--v:cloud_d1-->(1.68 ± 0.07) × 10⁻²<!--/v-->, compared with <!--v:cloud_ch10-->1.75 × 10⁻²<!--/v--> with the numerical parameters of chapter 10.

Finer numerical parameters change ⟨n⟩ on the D2 line by less than two standard errors, on the same 2,200 atoms. In the block model 128 radii and 32 levels with a step of 1 µs, as in chapter 10, change it by <!--v:cloud_numerics-->−6 ± 4<!--/v--> percent. With the whole tensor light shift at high field 60 radii and 20 levels with this step change it by <!--v:cloud_finer-->+12 ± 10<!--/v--> percent.

The trajectories with the whole tensor term step the ground amplitudes alone ([Appendix D](APPENDIX.md#d-trajectories-with-the-whole-tensor-light-shift)). For atoms at rest they follow the master equation of the coherent model ([`core/test_ensemble.py`](../../core/test_ensemble.py)).

## E. Fields beyond 50 G

The searches of this chapter hold the field within 50 G. Fig. V11.4 goes on to 65 G. On the axis every other setting is optimized again at each field, in the block model. The clouds keep the settings of an optimum, with the tones referred to the transitions at each field. Those of the D2 line add the scattering paths as rates, so that ⟨n⟩ at 30 G differs from Fig. 11.6.

![The mean occupation against the field from 45 to 65 G, on the axis and in the moving clouds](images/figV4_beyond.png)

*__Fig. V11.4. Fields up to <!--v:beyond_max-->65<!--/v--> G.__ (a) One atom on the axis, with the other settings optimized again at each field. (b) The moving clouds, each at the settings of an optimum, with the first point at its own field.*

A field above 50 G lowers ⟨n⟩ of no cloud. On the D1 line ⟨n⟩ stays within the statistical errors of its <!--v:beyond_d1-->(2.93 ± 0.14) × 10⁻²<!--/v--> at <!--v:beyond_d1_B-->47.5<!--/v--> G up to <!--v:beyond_max-->65<!--/v--> G. The cloud of the D2 line has its lowest ⟨n⟩ at <!--v:beyond_d2_B-->29.7<!--/v--> G, with <!--v:beyond_d2-->(6.01 ± 0.25) × 10⁻²<!--/v-->. At 45 G its ⟨n⟩ is <!--v:beyond_d2_45-->2.0<!--/v--> times higher. The settings that suit one atom on the axis at <!--v:beyond_top_B-->44.9<!--/v--> G do not suit the cloud, whose ⟨n⟩ is <!--v:beyond_top-->5.9<!--/v--> times higher with them.

## Reproduction

```bash
cd chapters/11_d2_line
python run.py      # results/*.json, below 0.6 GB per process, needs the results of chapters 7 and 10
python plots.py    # images/ and the generated tables and numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

Each part of a stage is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository. A part is read back by its name alone, so that the folder must be deleted after a change of `config.py` or of a setting. A stage runs alone by its name, for example `python run.py cloud_final`.

## References

1. A. Neuzner, M. Körber, S. Dürr, G. Rempe, and S. Ritter, Phys. Rev. A **92**, 053842 (2015).
