# 24. Tolerances and tuning

<!-- begin nav -->
[← 23. The atomic density](../23_density/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [25. Lattice in the LP₀₂ mode →](../25_lp02_lattice/README.md)
<!-- end nav -->

The chapters before set every tone relative to the lines of the atom, as if the laboratory knew them. This chapter turns the two designs of the D2 line into the knobs of a laboratory. It asks how far each knob may err and how a laboratory finds the settings. It then asks how far ⟨n⟩ spreads over the properties of the apparatus that are not measured yet.

The laser frequency, the laser power and the frequency of the first drive matter most. A laboratory that starts with errors in every knob reaches the designs with one scan of the power and one of the first drive. The apparatus matters more than the knobs. In light optimized for each of 32 likely apparatus the clock pair has a median ⟨n⟩ of <!--v:opt_median_ec-->0.078<!--/v--> and the stretched pair <!--v:opt_median_es-->0.031<!--/v-->, both with one EOM. With an AOM for each tone the medians are <!--v:opt_median_ac-->0.035<!--/v--> and <!--v:opt_median_as-->0.025<!--/v-->.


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

The returned light and the light in LP₀₂ decide most of the spread of the clock pair. Over their ranges they raise ⟨n⟩ by factors of <!--v:factor_0_tone-->3.4<!--/v--> and <!--v:factor_1_tone-->2.2<!--/v-->. Both come from the coupling of the light into the fiber. The stretched pair hardly depends on the returned light. Its ⟨n⟩ follows the atoms in a site and the light in LP₀₂. In a field whose error scatters by <!--v:sd_study-->5<!--/v--> mG rms its median is the one above, and with 10 and 20 mG it rises to <!--v:median_sd10-->0.039<!--/v--> and <!--v:median_sd20-->0.051<!--/v-->.

A better coupling returns at least 35 percent of the light and puts at most 0.3 percent of it into LP₀₂. With an extinction ratio of at least 25 dB the medians then fall to <!--v:median_coupled_tone-->0.053<!--/v--> and <!--v:median_coupled_stretched-->0.022<!--/v--> (thick lines in Fig. 24.4a).

## Light optimized for each apparatus

![The distribution of the mean axial occupation over 32 apparatus for every configuration with its light optimized in each of them, and the factor of each property](images/fig5_optimized.png)

*__Fig. 24.5. Every configuration in the same 32 apparatus,__ with every setting of its light optimized for each of them. (a) The share of the apparatus whose ⟨n⟩ lies below a value. The thin lines have the light found for the extinction ratio alone, with its tones on the lines of the apparatus. (b) The factor by which each property raises ⟨n⟩ between the two ends of its range, with its error from the 32 apparatus.*

In Fig. 24.4 only the tones follow the lines of each apparatus. A laboratory that tunes its light on the atoms goes further. Fig. 24.5 therefore optimizes every setting for each apparatus, over the same <!--v:draws-->32<!--/v--> for every configuration. Their light has 10 to 35 dB, and the field scatters by 10 mG from run to run.

With one EOM the clock pair has a median ⟨n⟩ of <!--v:opt_median_ec-->0.078<!--/v-->, where light found for the extinction ratio alone leaves <!--v:imp_clock-->0.17<!--/v-->. The stretched pair goes from <!--v:imp_s10-->0.048<!--/v--> to <!--v:opt_median_es-->0.031<!--/v--> and ends colder than the clock pair in every apparatus. In 68 percent of the apparatus ⟨n⟩ lies between <!--v:opt_from_ec-->0.051<!--/v--> and <!--v:opt_to_ec-->0.11<!--/v--> for the clock pair, and between <!--v:opt_from_es-->0.022<!--/v--> and <!--v:opt_to_es-->0.044<!--/v--> for the stretched pair. Of the trapped atoms <!--v:opt_ground_ec-->94<!--/v--> and <!--v:opt_ground_es-->98<!--/v--> percent are in the axial ground level, as medians.

With an AOM for each tone no beam returns through the fiber. The clock pair then has a median of <!--v:opt_median_ac-->0.035<!--/v--> and the stretched pair <!--v:opt_median_as-->0.025<!--/v-->.

The returned light accounts for <!--v:opt_part_0_ec-->46<!--/v--> percent of the spread of the clock pair in the light of one EOM. The purity follows with <!--v:opt_part_3_ec-->15<!--/v--> percent and the light in LP₀₂ with <!--v:opt_part_1_ec-->12<!--/v--> percent (Fig. 24.5b). The returned light hardly changes the stretched pair. The light in LP₀₂ accounts for <!--v:opt_part_1_es-->47<!--/v--> percent of its spread, and the atoms in a site for <!--v:opt_part_2_es-->23<!--/v--> percent. These shares have errors of up to <!--v:opt_part_error_es-->10<!--/v--> percent. The coupling at both ends of the fiber sets the returned light and the light in LP₀₂, and is therefore the first thing to measure and to improve.

One AOM for the returned beam serves all of them. Its best frequency has a median of <!--v:opt_aom-->125<!--/v--> MHz, with 68 percent of the apparatus between <!--v:opt_aom_from-->122<!--/v--> and <!--v:opt_aom_to-->133<!--/v--> MHz. An AOM diffracts best at its center frequency, which should lie there as well. Two passes far from it lower R.

The [validation](VALIDATION.md) lists the ranges and the numerical parameters.
