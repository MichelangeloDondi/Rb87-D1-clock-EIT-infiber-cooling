# Appendix 24. Tolerances and tuning

<!-- begin nav -->
[← 23. The atomic density](../23_density/README.md) · [24. Tolerances and tuning](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [25. Lattice in the LP₀₂ mode →](../25_lp02_lattice/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The tones and their tuning parameters](#a-the-tones-and-their-tuning-parameters) · [B. The curves](#b-the-curves) · [C. The apparatus](#c-the-apparatus) · [D. The fit to the apparatus](#d-the-fit-to-the-apparatus) · [E. The field for a measured apparatus](#e-the-field-for-a-measured-apparatus)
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
| returned power | the returned beam | all its powers in the same proportion |

</details>

For the clock pair every line of the EOM above 10⁻⁶ of the power is kept, as in [chapter 13](../13_second_drive/README.md). For the stretched pair the second drive is weak, and its line is followed alone.

## B. The curves

The curves of Fig. 24.1 come from the estimate of [chapter 32](../32_free_tones/APPENDIX.md#a-the-estimate) with 24 radii and three pairs of axial levels, at <!--v:curve_points-->25<!--/v--> errors of each parameter. Two moving clouds of <!--v:count-->1,100<!--/v--> atoms test each curve, on the same atoms and random numbers as the cloud without errors.

## C. The apparatus

![The mean axial occupation of both pairs in the 32 apparatus against each of their seven properties](images/figA1_conditions.png)

*__Fig. A24.1. The 32 apparatus.__ ⟨n⟩ of the clock pair and of the stretched pair in the light of one EOM, optimized for each apparatus, against its seven properties. The dotted lines mark the ideal conditions of the earlier chapters. Their light is pure, beyond the right end of panel b.*

The draws of the apparatus come from a scrambled Sobol sequence, which fills the ranges more evenly than independent random numbers (Fig. A24.1). The ranges are assumptions, wide enough to hold what the laboratory may find. The returned fraction R lies between 0.08 and 0.5 and is uniform in its logarithm. The extinction ratio of both beams is uniform between 10 and 35 dB, with ellipses at any angle.

Up to 3 percent of every beam is in LP₀₂, and the mean number of partners in a site is at most 5. The cloud starts at 100 to 200 µK across the core and at 0.17 of this temperature along the fiber. The radius of the mode lies between 18.2 and 19.8 µm. These four properties are uniform in their ranges. The power of the lattice has a normal distribution around 0.5 W per beam with a standard deviation of 8 percent.

The field scatters by 10 mG from run to run. In a cloud of ⁸⁵Rb from the same vapor an atom has 2.6 times the partners. Every search begins with the settings of chapters 14, 16 and 33 for either pair and light. It follows the gradient of the estimate of [chapter 32](../32_free_tones/APPENDIX.md#a-the-estimate) with 12 radii and three pairs of axial levels. A moving cloud of 440 atoms at the settings found gives ⟨n⟩.

The stretched pair with one EOM has a second optimum between <!--v:low_from-->36<!--/v--> and <!--v:low_to-->48<!--/v--> G, the lower one in <!--v:low_count-->24<!--/v--> of the <!--v:draws-->32<!--/v--> apparatus. With 3 percent of the light in LP₀₂ ⟨n⟩ of the clock pair is lower near 4 G than at 25 G, <!--v:near_lp3-->0.038<!--/v--> compared with <!--v:high_lp3-->0.048<!--/v-->.

Fig. 24.3c takes the light of the ideal conditions into each apparatus. Every tone keeps its frequency, and its Rabi frequency Ω becomes

```math
\Omega' = \Omega \sqrt{\frac{P'}{P}} \frac{w}{w'} \sqrt{\frac{R'}{R}}, \qquad (24.4)
```

with the power P, the radius w of the mode and the returned fraction R of the ideal conditions and those of the apparatus with a prime. The last factor holds for the returned tones alone. The power scatters by 10 percent rms, and each tone receives the wrong polarization of the apparatus. With the tones set again the detunings from the two resonances are held, and only the second drive keeps its frequency. Each cloud holds <!--v:left_atoms-->220<!--/v--> atoms with 24 axial levels. In 68 percent of the apparatus ⟨n⟩ lies between <!--v:left_from-->0.69<!--/v--> and <!--v:left_to-->2.4<!--/v--> with the light left as it is and between <!--v:again_from-->0.072<!--/v--> and <!--v:again_to-->0.34<!--/v--> with its tones set again.

The same search gives the light for the apparatus of the study with one property changed ([sensitivity to single conditions](../../docs/RESULTS.md#sensitivity-to-single-conditions)).

## D. The fit to the apparatus

The numbers of Eq. (24.3) come from a least-squares fit of ln⟨n⟩ to the clouds of the <!--v:draws-->32<!--/v--> apparatus and to those of the cases that change one condition. In light optimized for its purity a weak impurity adds to ⟨n⟩ in proportion to its power, and a strong one in proportion to its amplitude. The square root of Eq. (24.3) joins the two. The errors of Fig. 24.4b come from fits to cases picked again at random. With one case left out the formula gives its ⟨n⟩ within <!--v:law_left_cn-->14<!--/v--> percent rms for the clock pair and <!--v:law_left_sn-->29<!--/v--> percent for the stretched pair. It thus predicts <!--v:law_told_cn-->94<!--/v--> and <!--v:law_told_sn-->80<!--/v--> percent of the variance of ln⟨n⟩ of these cases. Where ⟨n⟩ is shuffled among the cases it predicts <!--v:law_chance_low-->−14<!--/v--> to <!--v:law_chance_high-->+6<!--/v--> percent, which agrees with zero.

The form of the formula was chosen with <!--v:law_count_cn-->eleven<!--/v--> clouds of the clock pair that were not used in the fit. They lie within <!--v:law_apart_cn-->11<!--/v--> percent rms of it.

The <!--v:fresh_sets-->16<!--/v--> new apparatus of Fig. 24.4a come from the ranges of [Appendix C](#c-the-apparatus) with another seed, drawn after this choice (`python run.py fresh`). Each search starts from the settings of the 32, and three clouds follow it. One further pass starts from the two best settings that lie apart. The clouds are those of the clock pair, with a statistical error of <!--v:fresh_sem_cn-->5<!--/v--> percent rms. Of the 16 values <!--v:fresh_near_cn-->15<!--/v--> lie in the band of 20 percent.

![The clouds of every apparatus over the formula against the returned light, the purity, the light in LP₀₂ and the partners in a site](images/figA2_rest.png)

*__Fig. A24.2. Residuals of the empirical formula.__ ⟨n⟩ of the clouds over Eq. (24.3) against each of the four properties of the apparatus. The band is 20 percent wide on each side.*

For the clock pair a fit to all cases together, the new ones included, changes no number of Eq. (24.3) by more than <!--v:fresh_moved-->0.6<!--/v--> standard errors. It misses an apparatus that is left out by <!--v:fresh_left_cn-->14<!--/v--> percent rms. Over the <!--v:fresh_all-->48<!--/v--> apparatus it accounts for <!--v:fresh_part_cn-->87<!--/v--> percent of the variance of ln⟨n⟩. In the 16 new ones alone Eq. (24.3) accounts for <!--v:fresh_told_cn-->91<!--/v--> percent.

The distance of the clock pair from the formula does not follow the returned light over most of its range (Fig. A24.2a). Where more than <!--v:much_returned-->40<!--/v--> percent of the light returns the clouds lie <!--v:much_above_cn-->13<!--/v--> ± <!--v:much_error_cn-->7<!--/v--> percent above the formula. In three other forms with five numbers less returned light raises the ideal value alone, this value and the impurity, or all but the partners. They miss an apparatus left out by <!--v:fresh_forms_cn-->14 to 16<!--/v--> percent, as Eq. (24.3) does.

The formula has no term for the initial temperature, the radius of the mode and the power of the lattice. In the clock pair their effect stays within the errors of the fit, since the light is optimized for each of them.

The factors of Fig. 24.3b follow from the formula. Each is the ratio of ⟨n⟩ at the two ends of the range of one property, averaged over the ranges of the others. The part of the property i in the spread is its first-order Sobol index

```math
S_i = \frac{\mathrm{Var}\left[\mathrm{E}(\ln\langle n\rangle \mid x_i)\right]}{\mathrm{Var}(\ln\langle n\rangle) + \sigma^2}, \qquad (24.5)
```

where E is the mean over the other properties at the value x_i of this one, and σ the rms distance of the clouds from the formula. The interactions make the rest of the variance of the formula. The light of AOMs alone has no returned beam, and its formula no exponent.

## E. The field for a measured apparatus

![The mean axial occupation of the clock pair at 25 G over that near 4 G against the extinction ratio and the light in LP₀₂, with the lines of the same value in both fields, and the ratio of the formula against that of the clouds](images/figA3_fields.png)

*__Fig. A24.3. The field with the lower ⟨n⟩.__ ⟨n⟩ of the clock pair with one EOM at 25 G over that near 4 G, in light optimized for each field. (a) Eq. (24.3) with the part of the hottest atoms, for a quarter of the light returned and one partner in a site. The lines give the same ⟨n⟩ in both fields for three returned fractions R, with the error for R = 0.25 as the gray band. (b) The ratio of the formula against that of the clouds in the 32 apparatus. In the gray quarters the formula names the other field.*

At 25 G the fit of Eq. (24.3) gives n₀ = <!--v:law_n0_ch-->11.9<!--/v-->, n<sub>ε</sub> = <!--v:law_c_ch-->7.2<!--/v-->, n₀₂ = <!--v:law_a_ch-->12.6<!--/v--> and n<sub>M</sub> = <!--v:law_b_ch-->4.4<!--/v--> in units of 10⁻³ and an exponent c<sub>R</sub> of <!--v:law_exponent_ch-->0.49<!--/v--> ± <!--v:law_exponent_err_ch-->0.04<!--/v-->. Compared with 4 G the impure light heats the atoms less, and the light in LP₀₂ and the missing returned light heat them more. Both fields give the same ⟨n⟩ for the share

```math
x_{02} = \frac{A_4 - F A_{25}}{F n_{02,25} - n_{02,4}}, \qquad A = \left(n_0^2 + n_\varepsilon^2\varepsilon\right)^{1/2} + n_M M + h, \qquad F = \left(\frac{0.5}{R}\right)^{c_{R,25} - c_{R,4}} \qquad (24.6)
```

of the light in LP₀₂, in percent, with the index of the field in gauss. The part h belongs to the hottest atoms, which the clouds leave out ([validation of chapter 14](../14_polarization/VALIDATION.md#f-the-axial-levels)). It is <!--v:hot_part_cn-->1.5<!--/v--> near 4 G, in the same units. The light at 25 G cools these atoms little, and there it is <!--v:hot_part_ch_20-->4.1<!--/v--> at 20 dB and <!--v:hot_part_ch_10-->1.7<!--/v--> at 10 dB. The field of 25 G gives the lower ⟨n⟩ below the share x₀₂. At 20 dB this is <!--v:same_half_20-->1.9<!--/v--> percent for half of the light returned and <!--v:same_20-->0.8<!--/v--> for a quarter. For a tenth the two fields agree only without light in LP₀₂. At 10 dB it lies above the 3 percent of the fit for all three.

A linear fit of the logarithm of the ratio to the 32 apparatus alone is a second way to this share, without the hottest atoms. For a quarter of the light returned it gives <!--v:direct_15-->2.6<!--/v--> percent at 15 dB and <!--v:direct_20-->1.5<!--/v--> at 20 dB, compared with <!--v:cut_15-->3.1<!--/v--> and <!--v:cut_20-->1.5<!--/v--> from Eq. (24.6) with h = 0. The formula names the field with the lower ⟨n⟩ in <!--v:same_right-->24<!--/v--> of the 32 apparatus, and in <!--v:same_clear_right-->10<!--/v--> of the <!--v:same_clear-->10<!--/v--> whose clouds differ by more than two standard errors. Its ratio misses that of the clouds by <!--v:same_rms-->17<!--/v--> percent rms, of which <!--v:same_noise-->15<!--/v--> percent are the errors of the clouds.
