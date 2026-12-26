# Chapter 33 validation

<!-- begin nav -->
[← 32. Light with free tones](../32_free_tones/README.md) · [33. Light from acousto-optic modulators alone](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [34. Two and three cooling channels →](../34_cooling_channels/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The lines](#a-the-lines) · [B. The spectrum of the vapor](#b-the-spectrum-of-the-vapor) · [C. The plans](#c-the-plans) · [D. The noise](#d-the-noise) · [E. The light beside the tones](#e-the-light-beside-the-tones) · [Reproduction](#reproduction) · [References](#references)
<!-- end contents -->

## A. The lines

The hyperfine lines follow from the diagonalization of the hyperfine interaction with the constants of `core/constants.py`. The lines of the two ground levels lie the measured ground splitting apart, within 1 Hz for both isotopes. The closed transitions stand within 0.2 MHz of the values of the tables [1, 2]. The frequencies of ⁸⁷Rb include the isotope shift of 78 MHz.

## B. The spectrum of the vapor

`core/vapor.py` solves the rate equations of every sublevel for atoms of every velocity. Two tests compare the spectrum with facts that do not enter this calculation.

- The strong signals peak within 2 MHz of the lines and crossover resonances of Sec. A.
- Without the pump beam, the absorption of ⁸⁷Rb from F = 2 over that of ⁸⁵Rb from F = 3 follows the abundances and the numbers of sublevels within 5 percent.

![The signal of the closed line of each isotope against the intensity of the pump beam, with crossed and with parallel polarizations](images/figV1_pump.png)

*__Fig. V33.1. The signal of the closed lines__ F = 3 → F′ = 4 of ⁸⁵Rb and F = 2 → F′ = 3 of ⁸⁷Rb against the intensity of the pump beam, over the largest absorption of the cell. Solid lines are for crossed linear polarizations of the two beams and dashed lines for parallel ones. The vertical line marks the pump of the chapter.*

Both closed lines grow with the pump beam (Fig. V33.1). At the saturation intensity their signals reach <!--v:crossed_85-->13<!--/v--> and <!--v:crossed_87-->5<!--/v--> percent of the absorption with crossed polarizations, and <!--v:parallel_85-->5<!--/v--> and <!--v:parallel_87-->3<!--/v--> percent with parallel ones. A weak pump beam with parallel polarization gathers the atoms in the sublevels that absorb the other beam most, so that the signal changes its sign.

## C. The plans

The frequency of the laser and the passes of the AOMs add up to every tone within 1 Hz. Every drive stays 8 MHz or more inside the range of its AOM. The laser of each plan stands at a line with at least a fifth of the strongest signal, and one reference alone takes the fewest AOMs for each isotope.

## D. The noise

`checks.py` follows a dark and a bright state while the phase between the probe and the control fluctuates, with a noise that is white up to 1.25 MHz. The photons that the atom scatters agree with Eq. (A33.1) within 10 percent.

## E. The light beside the tones

The curves of [Fig. 33.4](README.md#light-of-the-laser-in-the-fiber) come from the fast estimate of [chapter 32](../32_free_tones/APPENDIX.md#a-the-estimate). Moving clouds of 4400 atoms test it with light of the laser at 0.1 percent of the control. They use the same atoms with and without this light, in its worst polarization and direction.

| Rise of ⟨n⟩ | clouds | estimate |
|---|---|---|
| ⁸⁷Rb, clock pair | <!--v:rise_cloud_clock_87-->29 ± 5<!--/v--> % | <!--v:rise_estimate_clock_87-->12<!--/v--> % |
| ⁸⁷Rb, stretched pair | <!--v:rise_cloud_stretched_87-->38 ± 19<!--/v--> % | <!--v:rise_estimate_stretched_87-->40<!--/v--> % |

## Reproduction

```bash
cd chapters/33_aom_light
python run.py                       # results/*.json, both isotopes, an hour on ten processes and as long for the clouds
python plots.py                     # images/ and the generated numbers of the pages
python checks.py                    # one line PASS or FAIL per check
```

## References

1. D. A. Steck, *Rubidium 85 D Line Data*, revision 2.3.4 (2025), available online at https://steck.us/alkalidata.
2. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), available online at https://steck.us/alkalidata.
