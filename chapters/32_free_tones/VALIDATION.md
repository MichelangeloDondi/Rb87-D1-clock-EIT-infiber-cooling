# Chapter 32 validation

<!-- begin nav -->
[← 31. ⁸⁵Rb in the same lattice](../31_rubidium85/README.md) · [32. Light with free tones](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [33. Light from acousto-optic modulators alone →](../33_aom_light/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The estimate for an atom at rest](#a-the-estimate-for-an-atom-at-rest) · [B. The estimate for the moving clouds](#b-the-estimate-for-the-moving-clouds) · [C. The numerics of the clouds](#c-the-numerics-of-the-clouds) · [D. The light of the modulators](#d-the-light-of-the-modulators) · [Reproduction](#reproduction)
<!-- end contents -->

## A. The estimate for an atom at rest

`core/test_free.py` follows an atom at rest with the full master equation of the internal states and fourteen axial levels. The share of the atoms above the axial ground level after 0.3, 1, 3 and 10 ms agrees with that of the estimate within a quarter of its value and 0.01. The test covers the axis and a distance of 8 µm with one control, and the axis with two controls.

## B. The estimate for the moving clouds

![The estimate of the searches against the moving clouds of both isotopes](images/figv1_estimate.png)

*__Fig. V32.1. The estimate against the moving cloud__ for every condition of the chapter. The band is a factor of 1.5 on either side.*

Over <!--v:ratio_count-->30<!--/v--> clouds the median of the ratio of the cloud to the estimate is <!--v:ratio_mid-->1.37<!--/v-->, and 80 percent of the ratios lie between <!--v:ratio_low-->1.15<!--/v--> and <!--v:ratio_high-->1.51<!--/v--> (Fig. V32.1). The estimate ranks the settings. Every value that a page quotes is that of a cloud.

## C. The numerics of the clouds

Below 0.01 ⟨n⟩ rests on the few atoms that are still hot, and the strata of a single cloud understate its error by a factor of two to three. Every value therefore comes from several clouds of 1,100 trajectories with atoms of their own. There are eight clouds in pure light from 200/30 µK and four from another start. Each phase of the impurity and each error of the field has two. The spread of the clouds of a pair, taken over all its conditions, gives the errors.

Finer clouds have 64 radii in place of 40, 20 axial levels in place of 16, half the time step and 4,400 trajectories. The clock pair of the D2 line ends at <!--v:finer_clock-->(1.181 ± 0.073) × 10⁻²<!--/v--> and the stretched pair at <!--v:finer_stretched-->(5.31 ± 0.56) × 10⁻³<!--/v-->. With the numerics of the chapter they end at <!--v:base_clock-->(1.175 ± 0.043) × 10⁻²<!--/v--> and <!--v:base_stretched-->(5.65 ± 0.19) × 10⁻³<!--/v-->.

## D. The light of the modulators

The free tones and the model of [chapter 13](../13_second_drive/README.md) meet at one point, the four tones of the design to build now without the further lines of the EOM. The model of chapter 13 gives a cloud of <!--v:pm_lines_four-->(1.771 ± 0.047) × 10⁻²<!--/v--> there and that of the free tones <!--v:pm_step_0-->(1.768 ± 0.052) × 10⁻²<!--/v-->.

The estimate at this point is <!--v:step_estimate_0-->0.035<!--/v-->, twice the value of the clouds. The point lies far from the settings that the searches find, where both agree within the band of Fig. V32.1.

## Reproduction

```bash
cd chapters/32_free_tones
python run.py                       # results/*.json, both isotopes, below 0.8 GB per process
python plots.py                     # images/ and the generated numbers of the pages
python checks.py                    # one line PASS or FAIL per check
```

Every search and every cloud is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository.
