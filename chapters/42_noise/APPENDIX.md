# Appendix 42. The noise in the model

<!-- begin nav -->
[← 41. Experimental sequences](../41_sequences/README.md) · [42. Noise and its mitigation](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [43. Estimators of the axial occupation →](../43_claims/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The assumed laboratory](#a-the-assumed-laboratory) · [B. Field of the power line](#b-field-of-the-power-line) · [C. The beat of probe and control](#c-the-beat-of-probe-and-control) · [D. The common laser](#d-the-common-laser)
<!-- end contents -->

## A. The assumed laboratory

The gray arrows of Fig. 42.1 begin at the noise of a laboratory without the technique of the row and end at the noise with it. These values are assumptions for common equipment, and every laboratory replaces them with its own.

*__Table 42.1. The assumed noise,__ without and with the technique.*

<!-- begin sources -->
| Noise | Without | With | Technique |
|---|---|---|---|
| slow error of the field | 20 mG | 2 mG | calibration between the runs, a shield |
| field at 50 Hz | 5 mG | 0.5 mG | trigger on the power line, a coil that cancels it |
| frequency of the laser | 10 MHz | 0.5 MHz | lock to a line of rubidium |
| two-photon frequency | 1 kHz | 0.001 kHz | sources with a common clock |
| beat of probe and control | 0.5 kHz | 0.01 kHz | one laser, a common path |
| power of all tones | 10 percent | 1 percent | servo at the exit of the fiber |
| ratio of two tones | 5 percent | 0.5 percent | one servo for each tone |
| power of the lattice | 5 percent | 0.5 percent | servo at its AOMs |
| depth of the lattice, 600 kHz | −120 dB/Hz | −140 dB/Hz | a quiet laser and amplifier |
| phase of the lattice, 300 kHz | −120 dBc/Hz | −140 dBc/Hz | equal paths, quiet synthesizers |
<!-- end sources -->

The tolerances come from the schemes of [chapter 37](../37_best_scheme/README.md) at an extinction ratio of 20 dB, with one error at a time ([chapter 38](../38_changing_light/README.md#errors-of-the-light)). Those of the lattice, of the power line and of the beat hold in pure light.

## B. Field of the power line

The error of the field is A sin(2πft + φ) with f = 50 Hz, at the time t of the cooling. In the estimate the field is constant in each of 20 intervals, at the mean of this error, as in [chapter 41](../41_sequences/APPENDIX.md#b-settling-of-the-field). From 1.5 ms on they last 0.5 ms. The field of 50 Hz changes little within an atomic process, so that it is constant in each interval. [Chapter 29](../29_field_noise/README.md#field-drift-during-the-cooling) follows faster oscillations with the clouds.

## C. The beat of probe and control

A relative phase that diffuses gives the beat of the two beams a Lorentzian line of the width w (FWHM). The coherences between the two ground levels then decay at the rate πw. The master equation of the estimate takes the jump operator

```math
J = (2 \pi w)^{1/2} P_2, \qquad (\text{A}42.1)
```

with P₂ the projector on F = 2, for the light of the probe on F = 1 and of the control on F = 2. The dark state is mostly the sublevel of the probe. Its share (Ω_p/Ω_c)² in the other sublevel, below one percent, makes the atom insensitive to this noise.

## D. The common laser

A laser with the Lorentzian linewidth w has the noise of its phase S_φ(f) = w/πf² (one-sided). Between two beams with a difference d of their paths 4 sin²(πfd/c) of it is left, and half of the one-sided noise is 𝓛(f) of Eq. (42.1). Its effect on the atoms in the lattice is that of [Eq. (A37.2)](../37_best_scheme/APPENDIX.md#c-the-noise-of-the-lattice).
