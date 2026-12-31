# Chapter 42 validation

<!-- begin nav -->
[← 41. Experimental sequences](../41_sequences/README.md) · [42. Noise and its mitigation](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [43. Estimators of the axial occupation →](../43_claims/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The beat](#a-the-beat) · [B. Field of the power line](#b-field-of-the-power-line) · [Reproduction](#reproduction)
<!-- end contents -->

## A. The beat

Without a linewidth the generator with the jump operator of Eq. (A42.1) gives the estimate of [chapter 32](../32_free_tones/README.md). For two ground sublevels alone the coherence decays at πw, which the checks compare with the generator. The rise of ⟨n⟩ is proportional to w below 1 kHz.

## B. Field of the power line

At a tenth of the amplitude the mean over the phases exceeds the steady value by less than two percent up to 30 mG. The clouds of [chapter 29](../29_field_noise/README.md#field-drift-during-the-cooling) for the stretched pair in 29 G rise in the same way. They have 0.012 at 10 mG and 0.033 at 30 mG, against 0.011 in a steady field.

## Reproduction

```bash
cd chapters/42_noise
python run.py                       # results/*.json
python plots.py                     # images/ and the generated numbers of the pages
python checks.py
```
