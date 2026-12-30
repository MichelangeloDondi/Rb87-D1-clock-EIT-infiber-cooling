# 24. Tolerances and tuning

<!-- begin nav -->
[← 23. The atomic density](../23_density/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [25. Lattice in the LP₀₂ mode →](../25_lp02_lattice/README.md)
<!-- end nav -->

This chapter expresses the design to build now in the tuning parameters of the light, beside the stretched pair in the light of the same modulator. It gives the tolerance of each parameter. It then asks how far ⟨n⟩ spreads over the properties of the apparatus that are not measured yet.

The laser frequency, the laser power and the frequency of the first drive matter most. One scan of the power and one of the first drive find the settings. In light optimized for each of <!--v:draws-->32<!--/v--> likely apparatus the clock pair has a median ⟨n⟩ of <!--v:opt_median_cn-->0.063<!--/v--> and the stretched pair <!--v:opt_median_sn-->0.029<!--/v-->, both with one EOM. With an AOM for each tone the medians are <!--v:opt_median_ac-->0.037<!--/v--> and <!--v:opt_median_as-->0.025<!--/v-->. The purity of the light raises ⟨n⟩ of the clock pair most, and light in the mode LP₀₂ that of the stretched pair. For a measured apparatus an empirical formula with five fitted numbers gives the ⟨n⟩ of optimized light.

## Tuning parameters of the light

![The mean axial occupation of both pairs against the error of seven tuning parameters](images/fig1_knobs.png)

*__Fig. 24.1. Error of one parameter at a time.__ ⟨n⟩ between 7 and 10 ms over that of the design, for the clock pair and for the stretched pair in the light of one EOM on the D2 line. The lines are the estimate and the symbols moving clouds. The gray bands show what common equipment holds: 1 MHz for the laser, 2 percent for the powers and 5 mG for the field.*

One laser, one EOM with two drives and one AOM make all the light. The laser has the frequency ν_L and the power P. The two drives have the frequencies f₁ and f₂ and the powers P₁ and P₂. The forward beam then holds the lines

```math
\nu_\mathrm{L} + m f_1 + n f_2 \quad \text{with the amplitudes} \quad E_0 J_m(\beta_1) J_n(\beta_2), \qquad (24.1)
```

with E₀² proportional to P, and the squares of the depths of modulation β₁ and β₂ proportional to P₁ and P₂. The returned beam holds the same lines, shifted by f_A. One parameter therefore moves several tones at once.

Three parameters matter most (Fig. 24.1). In the clock pair ⟨n⟩ stays within <!--v:rise-->25<!--/v--> percent of the design while the laser frequency errs by <!--v:nu_low_tone-->−2.0<!--/v--> to <!--v:nu_high_tone-->+2.2<!--/v--> MHz, or the first drive by <!--v:f1_low_tone-->−6.8<!--/v--> to <!--v:f1_high_tone-->+9.4<!--/v--> kHz. In the stretched pair the ranges are <!--v:nu_low_stretched-->−3.2<!--/v--> to <!--v:nu_high_stretched-->+2.5<!--/v--> MHz and <!--v:f1_low_stretched-->−11<!--/v--> to <!--v:f1_high_stretched-->+13<!--/v--> kHz. The laser power may err by <!--v:P_low_tone-->−11<!--/v--> to <!--v:P_high_tone-->+13<!--/v--> percent in the clock pair. The powers of the two drives and the frequency of the second one hardly matter. The curve of the stretched pair for this frequency ends at −2 MHz, since a two-photon resonance that the model leaves out lies below it.

The field separates the two designs. The clock pair does not notice an error of 1 G. The stretched pair tolerates <!--v:B_low_stretched-->−8.3<!--/v--> to <!--v:B_high_stretched-->+9.3<!--/v--> mG, counted positive where the field is too strong.

## Resonance positions

![The mean axial occupation against the shifts of the dark and of the narrow resonance](images/fig2_resonances.png)

*__Fig. 24.2. Positions of the two resonances.__ Each symbol is a point of Fig. 24.1 for one of three parameters, at the shifts that its error causes on the axis. The star is the design, and the color is ⟨n⟩ over its value there.*

Two positions decide the cooling. The dark resonance of the probe and the control must lie at the carrier, within a few kHz. The narrow resonance lies above it by the light shift

```math
\delta_\mathrm{s} = \frac{1}{2} \left[ (\Delta^2 + \Omega_\mathrm{c}^2 + \Omega_\mathrm{p}^2)^{1/2} - \Delta \right] \qquad (24.2)
```

and must meet the red sideband at ω_z. The first drive moves the dark resonance alone (Fig. 24.2). The laser frequency changes Δ and with it the light shift, by <!--v:narrow_nu_tone-->−4.3<!--/v--> kHz per MHz in the clock pair. The power moves both, the light shift by <!--v:narrow_P_tone-->+3.7<!--/v--> kHz per percent and the dark resonance by <!--v:dark_P_tone-->+2.4<!--/v--> kHz per percent.

The occupation has a valley in this plane, along which both resonances move together. An error of the power runs along the valley and matters least. Errors of the laser frequency and of the first drive run across it.

Three parameters act on two positions, so that the power and the first drive reach every point of the plane. An error of the laser frequency needs no correction of its own. For each MHz the power changes by <!--v:by_P_tone-->+1.2<!--/v--> percent and the first drive by <!--v:by_f1_tone-->−4.2<!--/v--> kHz, and both resonances are back in their places. In the stretched pair 1 mG moves the dark resonance by <!--v:dark_B_stretched-->+1.4<!--/v--> kHz. The first drive undoes a constant error of the field as well, so that only its changes during a run count.

A laboratory that does not know its errors can thus scan these two parameters alone and read ⟨n⟩ with a Raman pulse. [Chapter 41](../41_sequences/README.md#finding-the-settings) follows 24 laboratories through such scans, with the counting noise of their runs. One scan of the power and one of the first drive bring them close to the designs.

## Unmeasured properties of the apparatus

![The distribution of the mean axial occupation over 32 apparatus for every configuration with its light optimized in each of them, the factor of each property, and the clock pair in light that is left as it is](images/fig3_apparatus.png)

*__Fig. 24.3. The prediction for an apparatus that is only partly known,__ with every setting of the light optimized for each of 32 apparatus in (a) and (b). (a) The share of the apparatus whose ⟨n⟩ lies below a value. (b) The factor by which each property raises ⟨n⟩ between the two ends of its range, from Eq. (24.3), with its error. (c) The clock pair with one EOM in the light of the ideal conditions left as it is, with its tones set again, and in optimized light.*

Seven properties of the apparatus are not known yet. Three belong to the cooling light: its returned part, purity and share in LP₀₂. The others are the power and the mode radius of the lattice and the temperature and the number of the atoms. The study draws <!--v:draws-->32<!--/v--> apparatus from the assumed ranges of [Appendix C](APPENDIX.md#c-the-apparatus) and optimizes the light for each of them (Fig. 24.3). The light has 10 to 35 dB, and the field scatters by 10 mG. Both cooling beams have the same profile, as for the best [launch](../19_guided_mode/README.md#the-launch-of-the-two-cooling-beams).

With one EOM the clock pair has a median ⟨n⟩ of <!--v:opt_median_cn-->0.063<!--/v--> and the stretched pair <!--v:opt_median_sn-->0.029<!--/v-->. In 68 percent of the apparatus it lies between <!--v:opt_from_cn-->0.041<!--/v--> and <!--v:opt_to_cn-->0.085<!--/v--> for the first and between <!--v:opt_from_sn-->0.020<!--/v--> and <!--v:opt_to_sn-->0.041<!--/v--> for the second. The medians err by up to <!--v:opt_choice_high-->11<!--/v--> percent ([validation](VALIDATION.md#the-apparatus)).

The light of the ideal conditions, left as it is and with a power that errs by 10 percent rms, leaves the clock pair at a median of <!--v:left_median-->1.8<!--/v-->. With its tones set again on the two resonances the median (Fig. 24.3c) is <!--v:again_median-->0.19<!--/v-->, and with every setting optimized <!--v:opt_median_cn-->0.063<!--/v-->. The option `--optimize` of [`simulate.py`](../../docs/TESTING.md#simulation-of-one-apparatus) searches the light for a measured apparatus.

At 25 G the same modulators bring the clock pair to a median of <!--v:opt_median_ch-->0.063<!--/v--> ([chapter 14](../14_polarization/README.md#the-field-as-a-remedy)). Below 15 dB ⟨n⟩ is lower in <!--v:high_impure_lower-->6<!--/v--> of <!--v:high_impure-->6<!--/v--> apparatus, by a median factor of <!--v:high_impure_ratio-->1.2<!--/v-->. Above 22 dB it is lower in <!--v:high_pure_lower-->6<!--/v--> of <!--v:high_pure-->16<!--/v-->.

With two EOMs or AOMs alone the clock pair has a median of <!--v:opt_median_ac-->0.037<!--/v--> and the stretched pair <!--v:opt_median_as-->0.025<!--/v-->. That of ⁸⁵Rb is <!--v:opt_median_hs-->0.040<!--/v-->, and [chapter 37](../37_best_scheme/README.md#the-same-conditions-for-both-methods) gives those of Raman pulses. In a magnetic shield ⟨n⟩ of the stretched pair is lower by <!--v:opt_gain_sn-->7<!--/v--> ± <!--v:opt_gain_sn_error-->4<!--/v--> percent with one EOM and by <!--v:opt_gain_as-->14<!--/v--> ± <!--v:opt_gain_as_error-->5<!--/v--> percent with two ([chapter 39](../39_circular_lattice/README.md#the-field-without-and-with-a-shield)).

## Empirical formula for a measured apparatus

![The mean axial occupation of the formula against that of the clouds for both pairs, and the part that each source of heat adds](images/fig4_law.png)

*__Fig. 24.4. ⟨n⟩ from the properties of the apparatus.__ (a) Eq. (24.3) against the clouds: those of the 32 apparatus, those that change one condition alone and those that took no part in the fit. The band is 20 percent wide on each side. (b) The parts of ⟨n⟩ with half of the light returned.*

Every imperfection adds its own part to ⟨n⟩, and less returned light raises all parts together. All these clouds follow

```math
\langle n\rangle \simeq \left(\frac{0.5}{R}\right)^{c_R} \left[\left(n_0^2 + n_\varepsilon^2\varepsilon\right)^{1/2} + n_{02} x_{02} + n_M M\right], \qquad (24.3)
```

with ε and x₀₂ the shares of the light in the wrong polarization and in LP₀₂ in percent, and M the mean number of partners in a site. For the clock pair n₀ = <!--v:law_n0_cn-->16.3<!--/v-->, n<sub>ε</sub> = <!--v:law_c_cn-->18.5<!--/v-->, n₀₂ = <!--v:law_a_cn-->7.3<!--/v--> and n<sub>M</sub> = <!--v:law_b_cn-->3.7<!--/v--> in units of 10⁻³. For the stretched pair they are <!--v:law_n0_sn-->6.6<!--/v-->, <!--v:law_c_sn-->1.8<!--/v-->, <!--v:law_a_sn-->7.9<!--/v--> and <!--v:law_b_sn-->2.6<!--/v-->. The exponent c<sub>R</sub> is <!--v:law_exponent_cn-->0.35<!--/v--> ± <!--v:law_exponent_err_cn-->0.05<!--/v--> and <!--v:law_exponent_sn-->0.13<!--/v--> ± <!--v:law_exponent_err_sn-->0.07<!--/v-->. The formula is an empirical fit to light optimized for each apparatus. It holds for R from 0.08 to 0.5, from 10 to 35 dB, up to 3 percent of the light in LP₀₂ and up to 5 partners.

For the clock pair the formula holds within <!--v:law_sets_cn-->16<!--/v--> percent rms over the 32 apparatus and within <!--v:law_single_cn-->13<!--/v--> percent when one condition changes. Clouds in other conditions that took no part in the fit lie within <!--v:law_apart_cn-->13<!--/v--> percent rms of it. For the stretched pair the three values are <!--v:law_sets_sn-->21<!--/v-->, <!--v:law_single_sn-->23<!--/v--> and <!--v:law_apart_sn-->11<!--/v--> percent. A laboratory that has measured these four properties reads from the formula the ⟨n⟩ that light optimized for them reaches. One percent of the light in LP₀₂ heats the clock pair as much as <!--v:law_ab_cn-->2<!--/v--> partners in a site or as an extinction ratio of <!--v:law_dB_cn-->21<!--/v--> dB.

In the formula the purity accounts for <!--v:opt_part_3_cn-->36<!--/v--> percent of the spread of the clock pair near 4 G, the returned light for <!--v:opt_part_0_cn-->23<!--/v-->, the light in LP₀₂ for <!--v:opt_part_1_cn-->14<!--/v--> and the atoms in a site for <!--v:opt_part_2_cn-->10<!--/v--> (Fig. 24.3b). These parts are the first-order Sobol indices of the four properties ([Appendix D](APPENDIX.md#d-the-fit-to-the-apparatus)). Their interactions make <!--v:law_joint_cn-->1.5<!--/v--> percent, and <!--v:law_rest_cn-->15<!--/v--> percent lie outside the formula. At 25 G the purity accounts for <!--v:opt_part_3_ch-->5<!--/v--> percent and the returned light for <!--v:opt_part_0_ch-->37<!--/v-->. For the stretched pair the light in LP₀₂ accounts for <!--v:opt_part_1_sn-->51<!--/v--> percent. The errors reach <!--v:opt_part_error_cn-->5<!--/v--> percent.

The formula also gives the gain from a better coupling into the fiber. With at least 35 percent of the light returned, 25 dB or more and at most 0.3 percent in LP₀₂ it gives a median of <!--v:law_better_cn-->0.030<!--/v--> for the clock pair and <!--v:law_better_sn-->0.015<!--/v--> for the stretched pair. A centered beam of the right radius leaves less than this share in LP₀₂ ([chapter 19](../19_guided_mode/README.md)).

## The AOM of the returned beam

![The mean axial occupation of both pairs against the drive of the AOM of the returned beam, with the ranges of common AOMs](images/fig5_drives.png)

*__Fig. 24.5. The drive of the AOM.__ ⟨n⟩ of both pairs in light of 20 dB against the drive of the AOM of the returned beam, with every other setting optimized for it and half of the light returned. The lines are the estimate and the symbols the clouds. The shaded areas are the ranges of common AOMs, named by their center frequencies.*

The returned light passes the AOM twice and is shifted by twice its drive. This shift sets the detunings of the repumper on F = 2 and of the probe against the control. A laboratory aligns the AOM to the Bragg angle of the drive that it uses, and the model keeps the returned fraction at R = 0.5.

The clock pair is coldest with a drive of <!--v:eq_aom-->134<!--/v--> MHz. Over the <!--v:draws-->32<!--/v--> apparatus its best drive lies between <!--v:fair_aom_from-->132<!--/v--> and <!--v:fair_aom_to-->142<!--/v--> MHz in 68 percent of them. At 118 MHz the estimate is <!--v:drive_clock-->17<!--/v--> percent higher. [Chapter 38](../38_changing_light/APPENDIX.md#e-the-frequency-of-the-aom-behind-the-fiber) has the curve in pure light and at 10 dB.

The stretched pair is coldest at 206 MHz. The drive of the clock pair serves it as well. At 135 MHz it ends at <!--v:now_ideal-->0.0087<!--/v--> in pure light, in place of <!--v:eq_d2_stretched_eom_pure-->0.0068<!--/v-->. At 20 dB the two values are <!--v:now_dB20-->0.0093<!--/v--> and <!--v:eq_d2_stretched_eom_20-->0.0071<!--/v-->, and at 10 dB <!--v:now_dB10-->0.011<!--/v--> and <!--v:eq_d2_stretched_eom_10-->0.0085<!--/v-->.

Its curve has a maximum near <!--v:drive_peak-->116<!--/v--> MHz. The first sideband of the forward beam is then close to |1,+1⟩ → |3′,+2⟩, a transition that the field of 50 G opens. Without this transition the estimate there is <!--v:drive_peak_off-->0.017<!--/v--> in place of <!--v:drive_peak_n-->0.025<!--/v-->. Below the maximum the pair has a second minimum near <!--v:drive_low-->97<!--/v--> MHz, with an estimate of <!--v:drive_low_n-->0.0091<!--/v-->.

[The first experiment](../../docs/FIRST_EXPERIMENT.md#the-conditions-of-the-apparatus) sets these conditions side by side for the clock pair, with a quarter of the light returned in impure light (stage `first`).

The [validation](VALIDATION.md) lists the ranges and the numerical parameters.
