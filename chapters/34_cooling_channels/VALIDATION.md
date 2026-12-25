# Chapter 34 validation

<!-- begin nav -->
[← 33. Light from acousto-optic modulators alone](../33_aom_light/README.md) · [34. Two and three cooling channels](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [35. Raman thermometry by repeated pulses →](../35_repeated_pulses/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The further tones](#a-the-further-tones) · [B. The estimate](#b-the-estimate) · [Reproduction](#reproduction)
<!-- end contents -->

## A. The further tones

`core/test_free.py` holds three tests of the further tones. The static frame of a second control and that of a second probe agree with the master equation in which the tone turns in time. Two further tones at frequencies that no frame holds are refused. The trajectories of an atom at rest with two controls follow its master equation.

## B. The estimate

The estimate and the clouds are shown together in [Fig. 34.2](README.md#two-and-three-channels). The ratio of the cloud to the estimate lies between <!--v:ratio_low-->1.2<!--/v--> and <!--v:ratio_high-->1.8<!--/v-->, as in [chapter 32](../32_free_tones/VALIDATION.md#b-the-estimate-for-the-moving-clouds). With ten distances from the axis in place of sixteen a search finds settings whose resonances lie on these distances, and the estimate falls below the cloud by a factor of two.

## Reproduction

```bash
cd chapters/34_cooling_channels
python run.py                       # results/*.json, both isotopes, below 0.8 GB per process
python plots.py                     # images/ and the generated numbers of the pages
python checks.py                    # one line PASS or FAIL per check
```

Every search and every cloud is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository.
