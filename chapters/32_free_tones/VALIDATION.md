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

Over <!--v:ratio_count-->30<!--/v--> clouds the median of the ratio of the cloud to the estimate is <!--v:ratio_mid-->1.19<!--/v-->, and 80 percent of the ratios lie between <!--v:ratio_low-->0.99<!--/v--> and <!--v:ratio_high-->1.39<!--/v--> (Fig. V32.1). The estimate ranks the settings. Every value that a page quotes is that of a cloud.

The pump and the repumper of a pair can stand at a two-photon resonance of two other sublevels. The model takes both tones as rates and leaves this coherence out. With either tone 2 MHz away the estimate of the stretched pair of the D1 line changes by at most 2 percent, so that a laboratory can avoid the resonance.

## C. The numerics of the clouds

Below 0.01 ⟨n⟩ rests on the few atoms that are still hot, and the strata of a single cloud understate its error by a factor of two to three. Every value therefore comes from several clouds of 1,100 trajectories with atoms of their own. There are eight clouds in pure light from 200/30 µK and four from another start. Each phase of the impurity and each error of the field has two. The spread of the clouds of a pair, taken over all its conditions, gives the errors.

Table V32.1 repeats three clouds with finer numerics. From 200/30 µK they have 64 radii in place of 40, 20 axial levels in place of 16, half the time step and 4,400 trajectories. From 400/60 µK they have 24 axial levels, in eight clouds of each kind.

*__Table V32.1. ⟨n⟩ with finer numerics__ on the D2 line in pure light.*

| Cloud | numerics of the chapter | finer numerics |
|---|---|---|
| clock pair, 200/30 µK | <!--v:base_clock-->(1.175 ± 0.043) × 10⁻²<!--/v--> | <!--v:finer_clock-->(1.181 ± 0.073) × 10⁻²<!--/v--> |
| stretched pair, 200/30 µK | <!--v:base_stretched-->(5.65 ± 0.19) × 10⁻³<!--/v--> | <!--v:finer_stretched-->(5.31 ± 0.56) × 10⁻³<!--/v--> |
| stretched pair, 400/60 µK | <!--v:hot_n_16-->(6.05 ± 0.59) × 10⁻³<!--/v--> | <!--v:hot_n_24-->(10.0 ± 2.4) × 10⁻³<!--/v--> |

A few atoms near the edge of the core heat up in a hot cloud and in impure light. From 400/60 µK <!--v:hot_share_24-->0.025<!--/v--> percent of the atoms are above level 7 after 10 ms and carry <!--v:hot_part_24-->45<!--/v--> percent of ⟨n⟩ with 24 levels. With both numbers of levels <!--v:hot_P0_24-->99.5<!--/v--> percent of the atoms are in the ground level, so that this share is the safer measure of a hot cloud. [Chapter 17](../17_stretched_pair/APPENDIX.md#e-impure-light-with-settings-of-its-own) gives the same comparison for the light of the EOM at 10 dB.

## D. The light of the modulators

The free tones and the model of [chapter 13](../13_second_drive/README.md) meet at one point, the four tones of the design to build now without the further lines of the EOM. The model of chapter 13 gives a cloud of <!--v:pm_lines_four-->(1.242 ± 0.052) × 10⁻²<!--/v--> there and that of the free tones <!--v:pm_step_0-->(1.275 ± 0.064) × 10⁻²<!--/v-->.

The estimate at this point is <!--v:step_estimate_0-->0.018<!--/v-->, twice the value of the clouds. The point lies far from the settings that the searches find, where both agree within the band of Fig. V32.1.

## Reproduction

```bash
cd chapters/32_free_tones
python run.py                       # results/*.json, both isotopes, below 0.8 GB per process
python plots.py                     # images/ and the generated numbers of the pages
python checks.py                    # one line PASS or FAIL per check
```

Every search and every cloud is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository.
