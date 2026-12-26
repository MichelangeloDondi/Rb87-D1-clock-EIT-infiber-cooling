# 24. Tolerances and tuning

<!-- begin nav -->
[← 23. The atomic density](../23_density/README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [25. Lattice in the LP₀₂ mode →](../25_lp02_lattice/README.md)
<!-- end nav -->

The chapters before set every tone relative to the lines of the atom, as if the laboratory knew them. This chapter turns the two designs of the D2 line into the knobs of a laboratory. It asks how far each knob may err and how a laboratory finds the settings. It then asks how far ⟨n⟩ spreads over the properties of the apparatus that are not measured yet.

The laser frequency, the laser power and the frequency of the first drive matter most. A laboratory that starts with errors in every knob reaches the designs with one scan of the power and one of the first drive. The apparatus matters more than the knobs. With its properties as uncertain as they are now the median of ⟨n⟩ is <!--v:median_set_again_tone-->0.14<!--/v--> for the clock pair and <!--v:median_set_again_stretched-->0.036<!--/v--> for the stretched pair. A better coupling of the light into the fiber lowers them to <!--v:median_coupled_tone-->0.053<!--/v--> and <!--v:median_coupled_stretched-->0.022<!--/v-->.

## The knobs of the laboratory

![The mean axial occupation of two designs against the error of seven knobs](images/fig1_knobs.png)

*__Fig. 24.1. One knob at a time.__ ⟨n⟩ between 7 and 10 ms over that of the design, for the clock pair with the second tone of the EOM and for the stretched pair, both on the D2 line. The gray bands show what common equipment holds: 1 MHz for the laser, 2 percent for the powers and 5 mG for the field.*

One laser, one EOM with two drives and one AOM make all the light. The laser has the frequency ν_L and the power P. The two drives have the frequencies f₁ and f₂ and the powers P₁ and P₂. The forward beam then holds the lines

```math
\nu_\mathrm{L} + m f_1 + n f_2 \quad \text{with the amplitudes} \quad E_0 J_m(\beta_1) J_n(\beta_2), \qquad (24.1)
```

with E₀² proportional to P, and the squares of the depths of modulation β₁ and β₂ proportional to P₁ and P₂. The returned beam holds the same lines, shifted by f_A. A knob therefore moves several tones at once.

Three knobs matter most (Fig. 24.1). In the clock pair ⟨n⟩ stays within <!--v:rise-->25<!--/v--> percent of the design while the laser frequency errs by <!--v:nu_low_tone-->−1.7<!--/v--> to <!--v:nu_high_tone-->+3.8<!--/v--> MHz, or the first drive by <!--v:f1_low_tone-->−6.9<!--/v--> to <!--v:f1_high_tone-->+15<!--/v--> kHz. In the stretched pair the ranges are <!--v:nu_low_stretched-->−0.8<!--/v--> to <!--v:nu_high_stretched-->+4.7<!--/v--> MHz and <!--v:f1_low_stretched-->−4.3<!--/v--> to <!--v:f1_high_stretched-->+20<!--/v--> kHz. The laser power may err by about ten percent. The powers of the two drives and the frequency of the second one hardly matter over the whole range of the figure.

The ranges are not symmetric. A laboratory should therefore start in their middle, with the laser 1 to 2 MHz above the design. There the stretched pair is even <!--v:better_stretched-->20<!--/v--> ± <!--v:better_err_stretched-->8<!--/v--> percent colder.

The field separates the two designs. The clock pair does not notice an error of 1 G. The stretched pair tolerates <!--v:B_low_stretched-->−3.6<!--/v--> to <!--v:B_high_stretched-->+15<!--/v--> mG, counted positive where the field is too strong.

## What the knobs move

![The mean axial occupation against the shifts of the dark and of the narrow resonance](images/fig2_resonances.png)

*__Fig. 24.2. The two resonances behind the knobs.__ Each symbol is a point of Fig. 24.1 for one of three knobs, at the shifts that its error causes on the axis. The star is the design, and the color is ⟨n⟩ over its value there.*

Two positions decide the cooling. The dark resonance of the probe and the control must lie at the carrier, within a few kHz. The narrow resonance lies above it by the light shift

```math
\delta_\mathrm{s} = \frac{1}{2} \left[ (\Delta^2 + \Omega_\mathrm{c}^2 + \Omega_\mathrm{p}^2)^{1/2} - \Delta \right] \qquad (24.2)
```

and must meet the red sideband at ω_z. The first drive moves the dark resonance alone (Fig. 24.2). The laser frequency changes Δ and with it the light shift, by <!--v:narrow_nu_tone-->−6.1<!--/v--> kHz per MHz in the clock pair. The power moves both, the light shift by <!--v:narrow_P_tone-->+3.3<!--/v--> kHz per percent and the dark resonance by <!--v:dark_P_tone-->+1.3<!--/v--> kHz per percent.

The occupation has a valley in this plane, along which both resonances move together. An error of the power runs along the valley and matters least. Errors of the laser frequency and of the first drive run across it.

Three knobs act on two positions, so that the power and the first drive reach every point of the plane. An error of the laser frequency needs no correction of its own. For each MHz the power changes by <!--v:by_P_tone-->+1.9<!--/v--> percent and the first drive by <!--v:by_f1_tone-->−3.3<!--/v--> kHz, and both resonances are back in their places. In the stretched pair 1 mG moves the dark resonance by <!--v:dark_B_stretched-->+1.4<!--/v--> kHz. The first drive undoes a constant error of the field as well, so that only its changes during a run count.

## Finding the settings

![The mean axial occupation of two designs while a laboratory scans one knob after the other](images/fig3_tuning.png)

*__Fig. 24.3. Tuning from errors in every knob.__ ⟨n⟩ at the start and after each scan of one knob over five values. The scans of the laser power and of the first drive are repeated with half the steps. The dotted lines are the designs.*

A laboratory does not know the errors of its knobs. It reads ⟨n⟩ with a Raman pulse ([chapter 15](../15_raman_thermometry/README.md)) and scans one knob at a time. Fig. 24.3 follows such scans from errors in every knob. The laser errs by <!--v:start_nu-->+3<!--/v--> MHz and <!--v:start_P-->−15<!--/v--> percent in power. The first drive errs by <!--v:start_f1-->+20<!--/v--> kHz and <!--v:start_P1-->+30<!--/v--> percent, and the second one by <!--v:start_f2-->−6<!--/v--> MHz and <!--v:start_P2-->+60<!--/v--> percent. The field of the stretched pair is <!--v:start_B-->+10<!--/v--> mG too strong. ⟨n⟩ is then <!--v:start_tone-->0.21<!--/v--> in the clock pair and <!--v:start_stretched-->0.038<!--/v--> in the stretched pair.

One scan of the power and one of the first drive bring ⟨n⟩ to <!--v:two_tone-->0.026<!--/v--> and <!--v:two_stretched-->0.012<!--/v-->, close to the <!--v:base_tone-->0.027<!--/v--> and <!--v:base_stretched-->0.011<!--/v--> of the designs. The other errors are still there. The last scan finds the best laser frequency at an error of <!--v:found_nu_tone-->+3.7<!--/v--> and <!--v:found_nu_stretched-->+2.9<!--/v--> MHz, that of the start, since the power has already made up for it. The further scans end at <!--v:end_tone-->0.025<!--/v--> and <!--v:end_stretched-->0.0090<!--/v--> and hardly improve the clouds. Two knobs and five readings of ⟨n⟩ for each scan are therefore enough.

## The apparatus that is not measured

![The distribution of the mean axial occupation over the apparatus that the laboratory may have, and the factor of each property](images/fig4_apparatus.png)

*__Fig. 24.4. The prediction for an apparatus that is only partly known.__ (a) The share of the apparatus whose ⟨n⟩ lies below a value, with the light of the design and with the tones set again. The thick lines are the apparatus with a better coupling. (b) The factor by which each property raises ⟨n⟩ between the two ends of its range, from Eq. (24.3), for the clock pair (open) and the stretched pair (full).*

Nine properties of the apparatus are not measured yet. Four of them belong to the cooling light: the returned part, the purity, the share in LP₀₂ and the power at the atoms. Two belong to the lattice, its power and the radius of its mode. The others are the temperature, the field and the number of atoms in a site. The study draws <!--v:draws-->32<!--/v--> apparatus from the assumed ranges of [Appendix C](APPENDIX.md#c-the-apparatus). Each of them cools a cloud with the light of the design, and then with its tones set again.

With the light of the design the clock pair hardly cools in most of these apparatus, with a median ⟨n⟩ of <!--v:median_held_tone-->0.82<!--/v-->. The stretched pair has <!--v:median_held_stretched-->0.20<!--/v--> (Fig. 24.4a). The tones must be set to the lines and to the axial frequency of the apparatus. The median is then <!--v:median_set_again_tone-->0.14<!--/v--> for the clock pair and <!--v:median_set_again_stretched-->0.036<!--/v--> for the stretched pair. In 68 percent of the apparatus ⟨n⟩ lies between <!--v:low_set_again_tone-->0.074<!--/v--> and <!--v:high_set_again_tone-->0.23<!--/v-->, and between <!--v:low_set_again_stretched-->0.023<!--/v--> and <!--v:high_set_again_stretched-->0.064<!--/v-->.

The effects of the properties multiply. All these clouds follow

```math
\langle n\rangle \simeq n_0 \left(\frac{0.5}{R}\right)^{c_R} \exp\left(c_s s + c_p N_\mathrm{p} + c_\varepsilon \varepsilon + c_T \frac{T_r}{100\ \mu\mathrm{K}}\right) \qquad (24.3)
```

within <!--v:law_rms_tone-->15<!--/v--> percent rms for the clock pair, with s and ε the shares of the light in LP₀₂ and in the wrong polarization in percent. [Appendix D](APPENDIX.md#d-the-fit-to-the-apparatus) gives the coefficients. A laboratory that has measured its apparatus reads its prediction from this law.

The returned light and the light in LP₀₂ decide most of the spread of the clock pair. Over their ranges they raise ⟨n⟩ by factors of <!--v:factor_0_tone-->3.4<!--/v--> and <!--v:factor_1_tone-->2.2<!--/v-->. Both come from the coupling of the light into the fiber. The stretched pair hardly depends on the returned light. In the same apparatus it is <!--v:ratio-->4<!--/v--> times colder than the clock pair in the median, and never warmer. This holds for the extinction ratios of the draws, 18 dB and better. Below about <!--v:same_dB-->18<!--/v--> dB it needs settings optimized for impure light and a field of 30 G or more to stay the colder one ([chapter 17](../17_stretched_pair/README.md#tolerances)). It also takes a field whose error scatters by <!--v:sd_study-->5<!--/v--> mG rms. With 10 and 20 mG rms its median rises to <!--v:median_sd10-->0.039<!--/v--> and <!--v:median_sd20-->0.051<!--/v-->, and it is the warmer one in <!--v:warmer_sd10-->1<!--/v--> and <!--v:warmer_sd20-->5<!--/v--> of the <!--v:draws-->32<!--/v--> apparatus. Its ⟨n⟩ follows the atoms in a site and the light in LP₀₂.

A better coupling returns at least 35 percent of the light and puts at most 0.3 percent of it into LP₀₂. With an extinction ratio of at least 25 dB the medians then fall to <!--v:median_coupled_tone-->0.053<!--/v--> and <!--v:median_coupled_stretched-->0.022<!--/v--> (thick lines in Fig. 24.4a). The coupling into the fiber is therefore the first thing to measure and to improve.

## Both pairs in impure light

![The mean axial occupation of both pairs in the same apparatus against the extinction ratio of the light, and the ratio of the two](images/fig5_impure.png)

*__Fig. 24.5. Both pairs in the same apparatus__ with light of 10 to 35 dB. (a) ⟨n⟩ of the clock pair and of the stretched pair, whose field scatters by 10 or 20 mG from run to run. The lines are trends. (b) ⟨n⟩ of the stretched pair over that of the clock pair.*

The apparatus above have light of at least 18 dB. A further set of 32 begins at 10 dB. Both pairs take the settings that [chapter 17](../17_stretched_pair/README.md#tolerances) finds for the extinction ratio of each apparatus. The clock pair has the AOM between 120 and 134 MHz, and the stretched pair a field of 50 G.

The clock pair has a median ⟨n⟩ of <!--v:imp_clock-->0.17<!--/v-->, with <!--v:imp_low_clock-->0.19<!--/v--> below 20 dB and <!--v:imp_high_clock-->0.14<!--/v--> above. The stretched pair has <!--v:imp_s10-->0.048<!--/v--> in a field that scatters by 10 mG and <!--v:imp_s20-->0.067<!--/v--> with 20 mG. In the same apparatus it is <!--v:imp_ratio_s10-->4.1<!--/v--> and <!--v:imp_ratio_s20-->3.2<!--/v--> times colder in the median. It is the warmer one in <!--v:imp_warmer_s10-->1<!--/v--> and <!--v:imp_warmer_s20-->6<!--/v--> of the <!--v:draws-->32<!--/v--> apparatus.

The purity of the light decides little of the spread. The correlation of ln⟨n⟩ with the extinction ratio is <!--v:imp_corr_clock_dB-->−0.2<!--/v--> for the clock pair and <!--v:imp_corr_s10_dB-->+0.1<!--/v--> for the stretched pair in a field with 10 mG. That of the clock pair is <!--v:imp_corr_clock_R-->−0.6<!--/v--> with the returned light and <!--v:imp_corr_clock_share-->+0.6<!--/v--> with the light in LP₀₂. For the stretched pair it is <!--v:imp_corr_s10_partners-->+0.6<!--/v--> with the number of partners in a site and <!--v:imp_corr_s10_field_mG-->+0.5<!--/v--> with the error of the field.

The [validation](VALIDATION.md) lists the ranges and the numerical parameters.
