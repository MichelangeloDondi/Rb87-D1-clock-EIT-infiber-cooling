# Chapter 33 validation

<!-- begin nav -->
[← 32. Light with free tones](../32_free_tones/README.md) · [33. Light from acousto-optic modulators alone](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [34. Two and three cooling channels →](../34_cooling_channels/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The lines](#a-the-lines) · [B. The sums of the drives](#b-the-sums-of-the-drives) · [C. The noise](#c-the-noise) · [Reproduction](#reproduction)
<!-- end contents -->

## A. The lines

The hyperfine lines follow from the diagonalization of the hyperfine interaction with the constants of `core/constants.py`. Half of the ground splitting agrees with the measured value within 1 Hz for both isotopes.

## B. The sums of the drives

For every pair the frequency of each tone equals the sum of the laser and of the passes of its modulators within 1 Hz. On the D2 line one arm of every plan stands at a hyperfine line or a crossover resonance.

## C. The noise

`checks.py` follows a dark and a bright state while the phase between the probe and the control fluctuates, with a noise that is white up to 1.25 MHz. The photons that the atom scatters agree with Eq. (A33.1) within 10 percent.

## Reproduction

```bash
cd chapters/33_aom_light
python run.py                       # results/*.json, both isotopes, ten minutes on ten processes
python plots.py                     # images/ and the generated numbers of the pages
python checks.py                    # one line PASS or FAIL per check
```
