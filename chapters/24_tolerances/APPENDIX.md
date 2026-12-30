# Appendix 24. Tolerances and tuning

<!-- begin nav -->
[← 23. The atomic density](../23_density/README.md) · [24. Tolerances and tuning](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [25. Lattice in the LP₀₂ mode →](../25_lp02_lattice/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The tones and their tuning parameters](#a-the-tones-and-their-tuning-parameters) · [B. The curves](#b-the-curves) · [C. The apparatus](#c-the-apparatus) · [D. The fit to the apparatus](#d-the-fit-to-the-apparatus)
<!-- end contents -->

## A. The tones and their tuning parameters

The settings of a design fix the frequency and the power of every tone at the atoms. From them follow the frequencies f₁ and f₂ of the two drives, their depths of modulation β₁ and β₂ and the field amplitude E₀ of the laser. Table 24.1 lists the effect of an error of each parameter on the tones.

<details>
<summary><b>Table 24.1. Effect of each tuning parameter.</b></summary>

| Parameter | Tones that move | How |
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

## B. The curves

The curves of Fig. 24.1 come from the estimate of [chapter 32](../32_free_tones/APPENDIX.md#a-the-estimate) with 24 radii and three pairs of axial levels, at <!--v:curve_points-->25<!--/v--> errors of each parameter. Two moving clouds of <!--v:count-->1,100<!--/v--> atoms test each curve, on the same atoms and random numbers as the cloud without errors.

## C. The apparatus

The draws of the apparatus come from a scrambled Sobol sequence, which fills the ranges more evenly than independent random numbers. The ranges of Table 24.2 are assumptions, wide enough to hold what the laboratory may find.

| Property | Range |
|---|---|
| returned fraction R, uniform in its logarithm | 0.08 to 0.5 |
| extinction ratio of both beams, with ellipses at any angle | 10 to 35 dB |
| share of LP₀₂ in every beam | 0 to 3 percent |
| partners in a site | 0 to 5 |
| radial temperature at the start, with 0.17 of it along the fiber | 100 to 200 µK |
| radius of the mode | 18.2 to 19.8 µm |
| power of the lattice, normal | 0.5 W ± 8 percent |

*Table 24.2. The ranges of the apparatus. The power of the lattice has a normal distribution with this standard deviation, and the others are uniform.*

The field scatters by 10 mG from run to run. In a cloud of ⁸⁵Rb from the same vapor an atom has 2.6 times the partners. Every search begins with the settings of chapters 14, 16 and 33 for either pair and light. It follows the gradient of the estimate of [chapter 32](../32_free_tones/APPENDIX.md#a-the-estimate) with 12 radii and three pairs of axial levels. A moving cloud of 440 atoms at the settings found gives ⟨n⟩.

The stretched pair with one EOM has a second optimum between <!--v:low_from-->36<!--/v--> and <!--v:low_to-->45<!--/v--> G, the lower one in <!--v:low_count-->22<!--/v--> of the <!--v:draws-->32<!--/v--> apparatus. With 3 percent of the light in LP₀₂ the clock pair stays colder near 4 G than at 25 G, at <!--v:near_lp3-->0.031<!--/v--> against <!--v:high_lp3-->0.038<!--/v-->.

Fig. 24.3c takes the light of the ideal conditions into each apparatus. Every tone keeps its frequency, and its Rabi frequency Ω becomes

```math
\Omega' = \Omega \sqrt{\frac{P'}{P}} \frac{w}{w'} \sqrt{\frac{R'}{R}}, \qquad (24.4)
```

with the power P, the radius w of the mode and the returned fraction R of the ideal conditions and those of the apparatus with a prime. The last factor holds for the returned tones alone. The power scatters by 10 percent rms, and each tone receives the wrong polarization of the apparatus. With the tones set again the detunings from the two resonances are held, and only the second drive keeps its frequency. Each cloud holds <!--v:left_atoms-->220<!--/v--> atoms with 24 axial levels. In 68 percent of the apparatus ⟨n⟩ lies between <!--v:left_from-->0.69<!--/v--> and <!--v:left_to-->2.4<!--/v--> with the light left as it is and between <!--v:again_from-->0.072<!--/v--> and <!--v:again_to-->0.30<!--/v--> with its tones set again.

The same search gives the light for the apparatus of the study with one property changed ([sensitivity to single conditions](../../docs/RESULTS.md#sensitivity-to-single-conditions)).

## D. The fit to the apparatus

The numbers of Eq. (24.3) come from a least-squares fit of ln⟨n⟩ to the clouds of the <!--v:draws-->32<!--/v--> apparatus and to those of the cases that change one condition. In light optimized for its purity a weak impurity adds to ⟨n⟩ in proportion to its power, and a strong one in proportion to its amplitude. The square root of Eq. (24.3) joins the two. The errors of Fig. 24.4b come from fits to cases picked again at random. With one case left out the formula gives its ⟨n⟩ within <!--v:law_left_cn-->18<!--/v--> percent rms for the clock pair and <!--v:law_left_sn-->28<!--/v--> percent for the stretched pair.

A further test takes <!--v:law_count_cn-->eleven<!--/v--> clouds of the clock pair that had no part in the fit. They differ in the returned light, the purity or the number of atoms. They lie within <!--v:law_apart_cn-->13<!--/v--> percent rms of the formula.

The formula has no term for the initial temperature, the radius of the mode and the power of the lattice. In the clock pair their effect stays within the errors of the fit, since the light is optimized for each of them.

The factors of Fig. 24.3b follow from the formula. Each is the ratio of ⟨n⟩ at the two ends of the range of one property, averaged over the ranges of the others. The part of the property i in the spread is its first-order Sobol index

```math
S_i = \frac{\mathrm{Var}\left[\mathrm{E}(\ln\langle n\rangle \mid x_i)\right]}{\mathrm{Var}(\ln\langle n\rangle) + \sigma^2}, \qquad (24.5)
```

where E is the mean over the other properties at the value x_i of this one, and σ the rms distance of the clouds from the formula. The interactions make the rest of the variance of the formula. The light of AOMs alone has no returned beam, and its formula no exponent.
