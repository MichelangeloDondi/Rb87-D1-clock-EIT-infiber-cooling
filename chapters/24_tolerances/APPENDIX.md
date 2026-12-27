# Appendix 24. Tolerances and tuning

<!-- begin nav -->
[← 23. The atomic density](../23_density/README.md) · [24. Tolerances and tuning](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [25. Lattice in the LP₀₂ mode →](../25_lp02_lattice/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The tones and their knobs](#a-the-tones-and-their-knobs) · [B. The scans](#b-the-scans) · [C. The apparatus](#c-the-apparatus) · [D. The fit to the apparatus](#d-the-fit-to-the-apparatus)
<!-- end contents -->

## A. The tones and their knobs

The settings of a design fix the frequency and the power of every tone at the atoms. From them follow the frequencies f₁ and f₂ of the two drives, their depths of modulation β₁ and β₂ and the field amplitude E₀ of the laser. Table 24.1 lists what an error of each knob does to the tones.

<details>
<summary><b>Table 24.1. What each knob moves.</b></summary>

| Knob | Tones that move | How |
|---|---|---|
| laser frequency ν_L | all | by the same frequency |
| laser power P | all | their powers in proportion to P |
| first drive, frequency f₁ | probe and F = 1 repumper | by the same frequency |
| first drive, power P₁ | the same two, and less the carriers | β₁² in proportion to P₁, powers J₁²(β₁) and J₀²(β₁) |
| second drive, frequency f₂ | dark-state pump | by the same frequency |
| second drive, power P₂ | the same tone, and less the carriers | β₂² in proportion to P₂ |
| field along the fiber B | none | the sublevels move instead |

</details>

For the clock pair every line of the EOM above 10⁻⁶ of the power is kept, as in [chapter 13](../13_second_drive/README.md). For the stretched pair the second drive is weak, and its line is followed alone.

## B. The scans

Each scan takes five values of one knob around its present one, two on either side. A parabola through ln⟨n⟩ gives the next value. If it has no minimum within the scan, the lowest of the five points gives it. The other knobs keep their errors meanwhile. The first scans of the laser power and of the first drive have steps of <!--v:step_0-->10<!--/v--> percent and <!--v:step_1-->12<!--/v--> kHz, and the second ones half of that. The scan of the second drive has steps of <!--v:step_4-->4<!--/v--> MHz, that of the power of the first drive <!--v:step_5-->20<!--/v--> percent and that of the laser frequency <!--v:step_6-->2<!--/v--> MHz.

## C. The apparatus

The draws of the apparatus come from a scrambled Sobol sequence, which fills the ranges more evenly than independent random numbers. The ranges of Table 24.2 are assumptions, wide enough to hold what the laboratory may find.

| Property | Unknown apparatus | Better coupling |
|---|---|---|
| returned fraction R, uniform in its logarithm | 0.08 to 0.5 | 0.35 to 0.5 |
| extinction ratio of both beams, with ellipses at any angle | 18 to 35 dB | 25 to 35 dB |
| share of LP₀₂ in every beam | 0 to 3 percent | 0 to 0.3 percent |
| power of the lattice, normal | 0.5 W ± 8 percent | the same |
| radius of the mode | 18.2 to 19.8 µm | the same |
| radial temperature at the start, with 0.17 of it along the fiber | 100 to 200 µK | the same |
| error of the field, normal | ± 50 mG for the clock pair and ± 5 mG for the stretched pair | the same |
| partners in a site | 0 to 5 | the same |
| power of the cooling light at the atoms, normal | ± 10 percent | the same |

*Table 24.2. The ranges of the apparatus. The normal distributions have the standard deviation that the table gives, and the others are uniform.*

Each apparatus is followed twice. First the light is that of the design, set in the lattice of the study. Then the tones are set again to the lines and to the axial frequency of this apparatus, with its power and its returned fraction known. The first half of the draws is made again for a better coupling into the fiber, with the tones set again. A centered beam of the right radius leaves less than 0.3 percent of the light in LP₀₂ ([chapter 19](../19_guided_mode/README.md)).

The apparatus of [Fig. 24.5](README.md#light-optimized-for-each-apparatus) take the first column of Table 24.2 with light of 10 to 35 dB. Their field scatters by 10 mG from run to run for every configuration. In a cloud of ⁸⁵Rb from the same vapor an atom has 2.6 times the partners. Every search begins with the settings that chapters 14, 16 and 33 found for either pair and light, ordered by their extinction ratio. It follows the gradient of the estimate of [chapter 32](../32_free_tones/APPENDIX.md#a-the-estimate) with 12 radii and three pairs of axial levels. With eight radii it would find settings that fit these radii alone, whose clouds end three times hotter. A moving cloud of 440 atoms at the settings found gives ⟨n⟩.

The same search gives the light for the apparatus of the study with one property changed ([one condition at a time](../../docs/RESULTS.md#one-condition-at-a-time)). The values that this chapter adds to that figure are means over four such clouds.

## D. The fit to the apparatus

The coefficients of Eq. (24.3) come from a least-squares fit of ln⟨n⟩ to all the clouds whose tones are set again. The stretched pair has the further term c_B B², with B the error of the field in units of 10 mG.

<!-- begin law -->
| Coefficient | clock pair | stretched pair |
|---|---|---|
| n₀ | 0.023 | 0.010 |
| c_R | +0.67 | −0.10 |
| c_s, per percent in LP₀₂ | +0.26 | +0.34 |
| c_p, per partner | +0.12 | +0.23 |
| c_ε, per percent of the wrong polarization | +0.20 | +0.34 |
| c_T | +0.24 | +0.00 |
| c_B | none | +0.49 |
| rms of the fit | 15 percent | 26 percent |
<!-- end law -->

*Table 24.3. The coefficients of Eq. (24.3) for the two designs of the D2 line.*
