# 24. Tolerances and tuning

<!-- begin nav -->
[← 23. The atomic density](../23_density/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [25. Lattice in the LP₀₂ mode →](../25_lp02_lattice/README.md)
<!-- end nav -->

This chapter expresses the design to build now in the tuning parameters of the light, beside the stretched pair in the light of the same modulator. It gives the tolerance of each parameter. It then gives the spread of ⟨n⟩ over the properties of the apparatus that are not measured yet.

The laser frequency, the frequency of the first drive and the powers of the laser and of the returned beam have the largest effect. One scan of the laser power and one of the first drive find the settings. In light optimized for each of <!--v:draws-->32<!--/v--> assumed apparatus the clock pair has a median ⟨n⟩ of <!--v:opt_median_cn-->0.062<!--/v--> and the stretched pair <!--v:opt_median_sn-->0.025<!--/v-->, both with one EOM. With an AOM for each tone the medians are <!--v:opt_median_ac-->0.035<!--/v--> and <!--v:opt_median_as-->0.023<!--/v-->. The purity of the light raises ⟨n⟩ of the clock pair most, and light in the mode LP₀₂ that of the stretched pair. For a measured apparatus an empirical formula with five fitted numbers gives the ⟨n⟩ of optimized light within about <!--v:law_near-->15<!--/v--> percent for the clock pair and 30 percent for the stretched pair.

## Tuning parameters of the light

![The mean axial occupation of both pairs against the error of eight parameters](images/fig1_parameters.png)

*__Fig. 24.1. Error of one parameter at a time.__ ⟨n⟩ between 7 and 10 ms over that of the design, for the clock pair and for the stretched pair in the light of one EOM on the D2 line. The lines are the estimate and the symbols moving clouds. The gray bands show what common equipment holds: 1 MHz for the laser, 2 percent for the powers and 5 mG for the field.*

One laser, one EOM with two drives and one AOM make all the light. The laser has the frequency ν_L and the power P. The two drives have the frequencies f₁ and f₂ and the powers P₁ and P₂. The forward beam then holds the lines

```math
\nu_\mathrm{L} + m f_1 + n f_2 \quad \text{with the amplitudes} \quad E_0 J_m(\beta_1) J_n(\beta_2), \qquad (24.1)
```

with E₀² proportional to P, and the squares of the depths of modulation β₁ and β₂ proportional to P₁ and P₂. The returned beam holds the same lines, shifted by f_A. One parameter therefore moves several tones at once.

Four parameters have the largest effect (Fig. 24.1). In the clock pair ⟨n⟩ stays within <!--v:rise-->25<!--/v--> percent of the design while the laser frequency deviates by <!--v:nu_low_tone-->−2.0<!--/v--> to <!--v:nu_high_tone-->+2.2<!--/v--> MHz, or the first drive by <!--v:f1_low_tone-->−6.8<!--/v--> to <!--v:f1_high_tone-->+9.4<!--/v--> kHz. In the stretched pair the ranges are <!--v:nu_low_stretched-->−3.2<!--/v--> to <!--v:nu_high_stretched-->+2.5<!--/v--> MHz and <!--v:f1_low_stretched-->−11<!--/v--> to <!--v:f1_high_stretched-->+13<!--/v--> kHz. The laser power may deviate by <!--v:P_low_tone-->−11<!--/v--> to <!--v:P_high_tone-->+13<!--/v--> percent in the clock pair, and the power of the returned beam alone by −<!--v:back_less_tone-->6<!--/v--> to +<!--v:back_more_tone-->9<!--/v--> percent. The powers of the two drives and the frequency of the second one have little effect. The curve of the stretched pair for this frequency ends at −2 MHz, since a two-photon resonance that the model leaves out lies below it.

The returned carrier shifts |2,+1⟩, and each percent of its power moves the dark resonance of the clock pair by <!--v:dark_back_tone-->+1.4<!--/v--> kHz. In the stretched pair this is <!--v:dark_back_stretched-->+0.3<!--/v--> kHz, and ⟨n⟩ changes little over the whole range. The returned light leaves the fiber on the path of the forward beam. A beam sampler there sends a part of it to a photodiode, which measures this error in every run with the coupling into the fiber included. The drive power of the AOM can then hold the power, or the first drive follows the shift of the dark resonance. With this resonance back in its place 10 percent less returned light raises ⟨n⟩ of the clock pair by only <!--v:returned_10-->9<!--/v--> percent.

The field separates the two designs. An error of 1 G has no effect on the clock pair. The stretched pair tolerates <!--v:B_low_stretched-->−8.3<!--/v--> to <!--v:B_high_stretched-->+9.3<!--/v--> mG, counted positive where the field is too strong.

## Resonance positions

![The mean axial occupation against the shifts of the dark and of the narrow resonance](images/fig2_resonances.png)

*__Fig. 24.2. Positions of the two resonances.__ Each symbol is a point of Fig. 24.1 for one of three parameters, at the shifts that its error causes on the axis. The star is the design, and the color is ⟨n⟩ over its value there.*

Two positions determine the cooling. The dark resonance of the probe and the control must lie at the carrier, within a few kHz. The narrow resonance lies above it by the light shift

```math
\delta_\mathrm{s} = \frac{1}{2} \left[ (\Delta^2 + \Omega_\mathrm{c}^2 + \Omega_\mathrm{p}^2)^{1/2} - \Delta \right] \qquad (24.2)
```

and must meet the red sideband at ω_z. The first drive moves the dark resonance alone (Fig. 24.2). The laser frequency changes Δ and with it the light shift, by <!--v:narrow_nu_tone-->−4.3<!--/v--> kHz per MHz in the clock pair. The power moves both, the light shift by <!--v:narrow_P_tone-->+3.7<!--/v--> kHz per percent and the dark resonance by <!--v:dark_P_tone-->+2.4<!--/v--> kHz per percent.

The occupation has a valley in this plane, along which both resonances move together. An error of the power runs along the valley and has the smallest effect. Errors of the laser frequency and of the first drive run across it.

Three parameters act on two positions, so that the power and the first drive reach every point of the plane. An error of the laser frequency needs no correction of its own. For each MHz the power changes by <!--v:by_P_tone-->+1.2<!--/v--> percent and the first drive by <!--v:by_f1_tone-->−4.2<!--/v--> kHz, and both resonances are back in their places. In the stretched pair 1 mG moves the dark resonance by <!--v:dark_B_stretched-->+1.4<!--/v--> kHz. The first drive undoes a constant error of the field or of the returned power as well, so that only their changes from run to run count.

A laboratory that does not know its errors can thus scan these two parameters alone and measure ⟨n⟩ with a Raman pulse. [Chapter 41](../41_sequences/README.md#tuning-procedure) follows 24 laboratories through such scans, with the counting noise of their runs. One scan of the power and one of the first drive bring them close to the designs.

## Unmeasured properties of the apparatus

![The distribution of the mean axial occupation over 32 apparatus for every configuration with its light optimized in each of them, the factor of each property, and the clock pair in light that is left as it is](images/fig3_apparatus.png)

*__Fig. 24.3. Prediction for a partly known apparatus,__ with every setting of the light optimized for each of 32 apparatus in (a) and (b). (a) The share of the apparatus whose ⟨n⟩ lies below a value. (b) The factor by which each property raises ⟨n⟩ between the two ends of its range, from Eq. (24.3), with its error. (c) The clock pair with one EOM in the light of the ideal conditions left as it is, with its tones set again, and in optimized light. The dashed blue line is the average over all launches.*

Three of the seven unknown properties belong to the cooling light: its returned part, purity and share in LP₀₂. The others are the power and mode radius of the lattice and the temperature and number of the atoms. The study draws <!--v:draws-->32<!--/v--> apparatus from [assumed ranges](APPENDIX.md#c-the-apparatus), with light of 10 to 35 dB and a field that scatters by 10 mG. It optimizes the light for each. Both cooling beams have the same profile, as for the best [launch](../19_guided_mode/README.md#the-launch-of-the-two-cooling-beams).

With one EOM the clock pair has a median ⟨n⟩ of <!--v:opt_median_cn-->0.062<!--/v--> and the stretched pair <!--v:opt_median_sn-->0.025<!--/v-->. In 68 percent of the apparatus the two lie between <!--v:opt_from_cn-->0.042<!--/v--> and <!--v:opt_to_cn-->0.099<!--/v--> and between <!--v:opt_from_sn-->0.017<!--/v--> and <!--v:opt_to_sn-->0.039<!--/v-->. The medians are uncertain by up to <!--v:opt_choice_high-->13<!--/v--> percent ([validation](VALIDATION.md#the-apparatus)). Averaged over all launches the median of the clock pair is <!--v:launch_median-->0.11<!--/v-->, with 68 percent between <!--v:launch_from-->0.069<!--/v--> and <!--v:launch_to-->0.15<!--/v-->.

In the light of the ideal conditions with an rms error of the power of 10 percent the clock pair has a median of <!--v:left_median-->1.6<!--/v--> (Fig. 24.3c). With the tones set again on the two resonances it has <!--v:again_median-->0.20<!--/v-->. In unchanged light the returned beam alone moves the dark resonance by <!--v:left_dark-->83<!--/v--> kHz rms, <!--v:left_times-->10<!--/v--> times the tolerance of the first drive.

At 25 G the clock pair has a median of <!--v:opt_median_ch-->0.070<!--/v--> ([chapter 14](../14_polarization/README.md#impure-light-in-a-stronger-field)). With a quarter of the light returned this field lowers ⟨n⟩ up to a share in LP₀₂ of <!--v:same_20-->0.8<!--/v--> percent at 20 dB, <!--v:same_15-->2.6<!--/v--> at 15 dB and 3 at 10 dB ([Appendix E](APPENDIX.md#e-the-field-for-a-measured-apparatus)).

With two EOMs or AOMs alone the medians of the two pairs are <!--v:opt_median_ac-->0.035<!--/v--> and <!--v:opt_median_as-->0.023<!--/v-->, and that of ⁸⁵Rb is <!--v:opt_median_hs-->0.041<!--/v-->. In a magnetic shield ⟨n⟩ of the stretched pair is lower by <!--v:opt_gain_sn-->12<!--/v--> ± <!--v:opt_gain_sn_error-->4<!--/v--> percent with one EOM and <!--v:opt_gain_as-->10<!--/v--> ± <!--v:opt_gain_as_error-->5<!--/v--> percent with two ([chapter 39](../39_circular_lattice/README.md#the-field-without-and-with-a-shield)).

## Empirical formula for a measured apparatus

![The mean axial occupation of the formula against that of the clouds for both pairs, and the part that each source of heat adds](images/fig4_law.png)

*__Fig. 24.4. ⟨n⟩ from the properties of the apparatus.__ (a) Eq. (24.3) against the clouds: those of the 32 apparatus, those that change one condition alone and those of 16 new apparatus, which took no part in the fit. The band is 20 percent wide on each side. (b) The parts of ⟨n⟩ with half of the light returned.*

Every imperfection adds its own part to ⟨n⟩, and less returned light raises all parts together. All these clouds follow

```math
\langle n\rangle \simeq \left(\frac{0.5}{R}\right)^{c_R} \left[\left(n_0^2 + n_\varepsilon^2\varepsilon\right)^{1/2} + n_{02} x_{02} + n_M M\right], \qquad (24.3)
```

with ε and x₀₂ the shares of the light in the wrong polarization and in LP₀₂ in percent, and M the mean number of partners in a site. For the clock pair n₀ = <!--v:law_n0_cn-->15.8<!--/v-->, n<sub>ε</sub> = <!--v:law_c_cn-->17.0<!--/v-->, n₀₂ = <!--v:law_a_cn-->9.5<!--/v--> and n<sub>M</sub> = <!--v:law_b_cn-->3.6<!--/v--> in units of 10⁻³. For the stretched pair they are <!--v:law_n0_sn-->6.3<!--/v-->, <!--v:law_c_sn-->1.5<!--/v-->, <!--v:law_a_sn-->7.0<!--/v--> and <!--v:law_b_sn-->3.0<!--/v-->. The exponent c<sub>R</sub> is <!--v:law_exponent_cn-->0.35<!--/v--> ± <!--v:law_exponent_err_cn-->0.04<!--/v--> and <!--v:law_exponent_sn-->0.09<!--/v--> ± <!--v:law_exponent_err_sn-->0.07<!--/v-->. This empirical fit holds for R from 0.08 to 0.5, from 10 to 35 dB, up to 3 percent of the light in LP₀₂ and up to 5 partners.

For the clock pair the formula holds within <!--v:law_sets_cn-->14<!--/v--> percent rms over the 32 apparatus and within <!--v:law_single_cn-->7<!--/v--> percent when one condition changes. For the stretched pair the two values are <!--v:law_sets_sn-->27<!--/v--> and <!--v:law_single_sn-->19<!--/v--> percent. The test of the formula takes <!--v:fresh_sets-->16<!--/v--> new apparatus, drawn after its form was fixed. The clouds of the clock pair in them lie within <!--v:fresh_rms_cn-->11<!--/v--> percent rms of it, and the largest distance is a factor of <!--v:fresh_worst_cn-->1.2<!--/v--> ([Appendix D](APPENDIX.md#d-the-fit-to-the-apparatus)). With this error the formula gives ⟨n⟩ of optimized light for a laboratory that has measured the four properties. The option `--optimize` of [`simulate.py`](../../docs/TESTING.md#simulation-of-one-apparatus) searches this light. One percent of the light in LP₀₂ raises ⟨n⟩ of the clock pair by the same amount as a mean number of partners of <!--v:law_ab_cn-->2.7<!--/v--> or an extinction ratio of <!--v:law_dB_cn-->19<!--/v--> dB.

In the formula the purity accounts for <!--v:opt_part_3_cn-->30<!--/v--> percent of the spread of the clock pair near 4 G, the returned light for <!--v:opt_part_0_cn-->24<!--/v-->, the light in LP₀₂ for <!--v:opt_part_1_cn-->24<!--/v--> and the atoms in a site for <!--v:opt_part_2_cn-->9<!--/v--> (Fig. 24.3b). These parts are the first-order Sobol indices of the four properties ([Appendix D](APPENDIX.md#d-the-fit-to-the-apparatus)). Their interactions make <!--v:law_joint_cn-->1.7<!--/v--> percent, and <!--v:law_rest_cn-->11<!--/v--> percent lie outside the formula. At 25 G the purity accounts for <!--v:opt_part_3_ch-->4<!--/v--> percent and the returned light for <!--v:opt_part_0_ch-->37<!--/v-->. For the stretched pair the light in LP₀₂ accounts for <!--v:opt_part_1_sn-->40<!--/v--> percent. The errors reach <!--v:opt_part_error_cn-->5<!--/v--> percent.

The formula also gives the effect of a better coupling into the fiber. With at least 35 percent of the light returned, 25 dB or more and at most 0.3 percent in LP₀₂ it gives a median of <!--v:law_better_cn-->0.029<!--/v--> for the clock pair and <!--v:law_better_sn-->0.015<!--/v--> for the stretched pair. A centered beam of the right radius leaves less than this share in LP₀₂ ([chapter 19](../19_guided_mode/README.md)).

## The AOM of the returned beam

![The mean axial occupation of both pairs against the drive of the AOM of the returned beam, with the ranges of common AOMs](images/fig5_drives.png)

*__Fig. 24.5. The drive of the AOM.__ ⟨n⟩ of both pairs in light of 20 dB against the drive of the AOM of the returned beam, with every other setting optimized for it and half of the light returned. The lines are the estimate and the symbols the clouds. The shaded areas are the ranges of common AOMs, named by their center frequencies.*

The returned light passes the AOM twice and is shifted by twice its drive. This shift sets the detunings of the repumper on F = 2 and of the probe against the control. A laboratory aligns the AOM to the Bragg angle of the drive that it uses, and the model keeps the returned fraction at R = 0.5.

The clock pair has its lowest ⟨n⟩ with a drive of <!--v:eq_aom-->134<!--/v--> MHz. Over the <!--v:draws-->32<!--/v--> apparatus its best drive lies between <!--v:fair_aom_from-->133<!--/v--> and <!--v:fair_aom_to-->142<!--/v--> MHz in 68 percent of them. At 118 MHz the estimate is <!--v:drive_clock-->17<!--/v--> percent higher. [Chapter 38](../38_changing_light/APPENDIX.md#e-the-frequency-of-the-aom-behind-the-fiber) has the curve in pure light and at 10 dB.

The stretched pair has its lowest ⟨n⟩ at 206 MHz. The drive of the clock pair can also be used for it. At 135 MHz it reaches <!--v:now_ideal-->0.0087<!--/v--> in pure light, compared with <!--v:eq_d2_stretched_eom_pure-->0.0068<!--/v-->. At 20 dB the two values are <!--v:now_dB20-->0.0093<!--/v--> and <!--v:eq_d2_stretched_eom_20-->0.0071<!--/v-->, and at 10 dB <!--v:now_dB10-->0.011<!--/v--> and <!--v:eq_d2_stretched_eom_10-->0.0085<!--/v-->.

Its curve has a maximum near <!--v:drive_peak-->116<!--/v--> MHz. The first sideband of the forward beam is then close to |1,+1⟩ → |3′,+2⟩, a transition that the field of 50 G opens. Without this transition the estimate there is <!--v:drive_peak_off-->0.017<!--/v-->, compared with <!--v:drive_peak_n-->0.025<!--/v-->. Below the maximum the pair has a second minimum near <!--v:drive_low-->97<!--/v--> MHz, with an estimate of <!--v:drive_low_n-->0.0091<!--/v-->.

[The first experiment](../../docs/FIRST_EXPERIMENT.md#the-conditions-of-the-apparatus) compares these conditions for the clock pair, with a quarter of the light returned in impure light (stage `first`).

The [validation](VALIDATION.md) lists the ranges and the numerical parameters.
