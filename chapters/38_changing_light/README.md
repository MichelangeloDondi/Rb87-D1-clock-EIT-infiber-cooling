# 38. Time-dependent cooling light

<!-- begin nav -->
[← 37. Cooling schemes under equal conditions](../37_best_scheme/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [39. Circularly polarized lattice →](../39_circular_lattice/README.md)
<!-- end nav -->

The earlier chapters hold the light for the whole cooling. The modulators of [chapter 33](../33_aom_light/README.md) set the power and the frequency of each tone within a microsecond, so that both can also follow a program. This chapter gives the decrease of ⟨n⟩ by such a program, the light in which it occurs and the parameter that has to change. It also gives the errors of the light that a servo has to remove.

With an AOM for each tone the stretched pair reaches ⟨n⟩ = <!--v:r_stretched_default-->0.0040<!--/v--> and the clock pair <!--v:r_clock_default-->0.0093<!--/v-->. The same search finds <!--v:c_stretched_default-->0.0066<!--/v--> and <!--v:c_clock_default-->0.012<!--/v--> in constant light, and the longer common search of [chapter 14](../14_polarization/README.md#optimized-light-at-each-purity) <!--v:eq_d2_stretched_aoms_pure-->0.0058<!--/v--> and <!--v:eq_d2_clock_aoms_pure-->0.011<!--/v-->. One parameter, the power of the probe or a chirp of the laser, gives most of the decrease in the stretched pair and about half of it in the clock pair.

The same search gives a lower ⟨n⟩ in constant light for one laser with one EOM. With the AOM at 120 MHz, compared with the 99 MHz of [chapter 13](../13_second_drive/README.md), ⟨n⟩ falls from 0.028 to <!--v:c_modulators_default-->0.018<!--/v--> with the same set of parts ([appendix](APPENDIX.md#e-the-frequency-of-the-aom-behind-the-fiber)). The common search of [chapter 14](../14_polarization/README.md#optimized-light-at-each-purity) continues from there and gives <!--v:common_aom-->134<!--/v--> MHz with <!--v:common_n-->0.016<!--/v-->, the design to build now.

## The programs

![The power and the frequency of each tone against the time for the stretched pair and for the clock pair of the D2 line](images/fig1_ramps.png)

*__Fig. 38.1. The programs of the light__ found from 200/30 µK. (a, b) The power of each tone over its power at the end. (c, d) Its frequency from that at the end.*

Every setting of the light relaxes from a first to a last value,

```math
\mathbf{x}(t) = \mathbf{x} + \mathbf{a} e^{-t/\tau}. \qquad (38.1)
```

The settings x are those of [chapter 32](../32_free_tones/README.md). They give the detuning Δ and the ratio of the two Rabi frequencies, the place of both resonances, and the detuning and power of each pump. The magnetic field stays constant, since coils change it too slowly. The search takes x, a and τ together. It starts from the best constant light, which it finds again with the same number of trials ([appendix](APPENDIX.md#b-the-search)).

In the stretched pair the probe starts <!--v:probe_stretched-->17<!--/v--> times stronger than it ends, and control and probe start <!--v:laser_stretched-->15<!--/v--> MHz closer to their transition (Fig. 38.1a and c). Both relax with τ = <!--v:tau_stretched-->1.8<!--/v--> ms. In the clock pair the detuning changes little. Its probe starts <!--v:probe_clock-->6<!--/v--> times stronger, and its repumper on F = 2 starts at <!--v:repumper_clock-->7<!--/v--> percent of its last power (Fig. 38.1b).

## Cooling rate and final occupation

![The mean occupation against the time with the light of the start held, with that of the end held, in the best constant light and with the ramp](images/fig2_held.png)

*__Fig. 38.2. The two ends of the ramp,__ in the estimate from 200/30 µK. The dotted lines hold the light of the start or of the end of the ramp. The solid line changes from the one to the other. The vertical line marks the 10 ms of every search.*

One constant light has to compromise between a fast cooling and a low limit. The light at the start of the ramp brings the stretched pair to <!--v:start_1500_stretched-->0.014<!--/v--> within 1.5 ms, close to its limit of <!--v:start_limit_stretched-->0.013<!--/v--> (Fig. 38.2a). The light at the end has the limit <!--v:end_limit_stretched-->0.0034<!--/v--> and needs 50 ms to reach it. The ramp arrives there within 7 ms.

The closed forms of [Sect. T.11](../../theory/cooling_rates.md#t11-cooling-condition-and-cooling-limit) contain the same relation. Their limit falls as Δ⁻², and the rate at which an atom returns to the dark state falls as Δ⁻¹. A stronger probe cools faster, up to this return. The start of the ramp has the smaller detuning and the stronger probe.

For the clock pair the light at the start is not faster than the best constant light (Fig. 38.2b). Its ramp again reaches the limit of its last light, <!--v:end_limit_clock-->0.0086<!--/v-->, which lies <!--v:limit_gain_clock-->8<!--/v--> percent below that of the best constant light.

## The clouds from three temperatures

![The mean occupation of the moving clouds against the time in constant and in changing light from three initial temperatures](images/fig3_time.png)

*__Fig. 38.3. The moving clouds__ in the best constant light and with the ramp, from (left to right) 100/15, 200/30 and 400/60 µK. Every cloud has settings of its own.*

For the stretched pair the program mainly shortens the cooling. With the program it is <!--v:r3_stretched_default-->0.0063<!--/v--> after 3 ms, where constant light has <!--v:c3_stretched_default-->0.026<!--/v--> (Fig. 38.3b). From 400/60 µK the two values are <!--v:r3_stretched_hotter-->0.0083<!--/v--> and <!--v:c3_stretched_hotter-->0.035<!--/v-->. A cooling of 3 to 5 ms then replaces one of 10 ms.

After 10 ms the program lowers ⟨n⟩ of a hot cloud more than that of a cold one. From 400/60 µK the stretched pair reaches <!--v:r_stretched_hotter-->0.0042<!--/v--> and the clock pair <!--v:r_clock_hotter-->0.0093<!--/v-->, compared with <!--v:c_stretched_hotter-->0.0065<!--/v--> and <!--v:c_clock_hotter-->0.013<!--/v--> in constant light. From 100/15 µK the stretched pair reaches <!--v:r_stretched_colder-->0.0031<!--/v--> with the program and <!--v:c_stretched_colder-->0.0038<!--/v--> without it. The program brings it to the same value from every initial temperature.

## Programmed parameters

![The gain of programs that change a few parameters of the light against that of every setting](images/fig4_parameters.png)

*__Fig. 38.4. Programs of a few parameters.__ ⟨n⟩ of (a) the stretched pair and (b) the clock pair of the D2 line, in the moving clouds (full) and in the estimate (open). The settings that a program does not name stay constant.*

A laboratory would program as few parameters as possible. A chirp moves the laser and with it every tone alike. For the stretched pair it starts <!--v:labl_chirp_stretched-->16<!--/v--> MHz closer to the line and reaches ⟨n⟩ = <!--v:lab_chirp_stretched-->0.0043<!--/v-->, compared with <!--v:c_stretched_default-->0.0066<!--/v--> in constant light. A ramp of the power of the probe alone has nearly the same effect, with <!--v:lab_probe_stretched-->0.0045<!--/v-->. The probe then starts <!--v:labp_probe_stretched-->19<!--/v--> times stronger than it ends and falls with τ = <!--v:labt_probe_stretched-->2.0<!--/v--> ms. Its frequency follows by <!--v:labf_probe_stretched-->75<!--/v--> kHz, the light shift of the stronger probe.

For the clock pair one parameter gives about half of the decrease. It reaches <!--v:lab_chirp_clock-->0.010<!--/v--> with a chirp and <!--v:lab_probe_clock-->0.010<!--/v--> with the probe alone, compared with <!--v:c_clock_default-->0.012<!--/v--> in constant light. With the powers of the probe and of both pumps it reaches <!--v:lab_pumps_clock-->0.0098<!--/v-->, and the whole program reaches <!--v:r_clock_default-->0.0093<!--/v-->. The repumper on F = 2 is the one that has to change with the probe ([Appendix C](APPENDIX.md#c-the-settings-that-have-to-change)).

One ramp is therefore enough for either pair, on the radio-frequency power of the AOM of the probe. The other parameters lower ⟨n⟩ by a further tenth.

## Effect of a program on each configuration

![The gain of a program for six kinds of light after three milliseconds and at the end, and the mean occupation against the number of partners in a site](images/fig5_gains.png)

*__Fig. 38.5. Effect of a program.__ ⟨n⟩ of the moving clouds (a) after 3 ms and (b) from 7 to 10 ms, from constant light (symbol) to the program (arrow), each with settings of its own. (c) The estimate for the stretched pair against the number of partners in a site, with settings optimized for one atom or for 1.4 partners. The symbols are clouds.*

With an AOM for each tone a program lowers ⟨n⟩ of every pair of both lines, apart from the two probes of the D1 line ([chapter 34](../34_cooling_channels/README.md)). These reach <!--v:r_d1_clock_default-->0.0075<!--/v--> with a program and <!--v:c_d1_clock_default-->0.0071<!--/v--> without one. The stretched pair of the D1 line falls from <!--v:c_d1_stretched_default-->0.0089<!--/v--> to <!--v:r_d1_stretched_default-->0.0063<!--/v-->.

The light of one EOM can follow a program as well, through the powers and the frequencies of its two drives. The clock pair then falls from <!--v:c_modulators_default-->0.018<!--/v--> to <!--v:r_modulators_default-->0.015<!--/v-->. The stretched pair in 50 G only cools faster. After 3 ms it is <!--v:r3_pair50_default-->0.0099<!--/v-->, compared with <!--v:c3_pair50_default-->0.019<!--/v--> in constant light, and both reach about 0.008.

Several atoms in a site remove this decrease. A program ends in light that cools slowly, and an atom that a collision has heated returns slowly there. With 1.4 partners ⟨n⟩ is <!--v:sh_r1-->0.021<!--/v--> with the program for one atom and <!--v:sh_c1-->0.013<!--/v--> in constant light. Settings optimized for this cloud bring constant light to <!--v:sh_c-->0.0097<!--/v-->, and in the estimate a program then gives no lower ⟨n⟩.

## Errors of the light

![The rise of the mean occupation with an error of the lattice, of the power and the frequency of the light, and of the field, for the schemes of chapter 37](images/fig6_servo.png)

*__Fig. 38.6. One error at a time,__ in constant light at an extinction ratio of 20 dB. Each panel gives ⟨n⟩ of four schemes of [chapter 37](../37_best_scheme/README.md) over that with exact settings, in the estimate from 200/30 µK. A wrong power of the lattice also changes the axial frequency.*

Most of these errors need no servo. An error of 4 percent in the power of the lattice changes ⟨n⟩ of every scheme by at most <!--v:err_lattice-->7<!--/v--> percent (Fig. 38.6a). One of 10 percent in the power of the probe or of the pump on F = 1 changes that of the EIT schemes by at most <!--v:err_weak-->6<!--/v--> percent.

The clock pair needs the right ratio of the control to its repumper on F = 2. With an error of 10 percent in the control alone ⟨n⟩ is <!--v:err_control-->2.2 to 2.5<!--/v--> times larger, and with one in the repumper alone <!--v:err_repumper-->1.4 to 1.6<!--/v--> times. With the same error of 10 percent in every tone it rises by at most <!--v:err_common-->19<!--/v--> percent, since the light shifts of the two then change together (Fig. 38.6b and c). A drift of the laser power or of the coupling into a common fiber therefore has little effect.

The laser has to stay within 2 MHz of its frequency, where ⟨n⟩ rises by at most <!--v:err_laser_2-->35<!--/v--> percent. At 5 MHz ⟨n⟩ of the EIT schemes is higher by factors of <!--v:err_laser_5-->2.1 to 3.7<!--/v--> (Fig. 38.6d). A lock to a line of saturated absorption keeps this limit. The difference of the two frequencies has to be right within 10 kHz (Fig. 38.6e). Radio-frequency sources with a common clock keep it much more stable, so that its setting has an effect and its stability has none.

The field is the critical error of the stretched pair, with a factor of <!--v:err_field_10-->1.6<!--/v--> at 10 mG and <!--v:err_field_20-->2.4<!--/v--> at 20 mG (Fig. 38.6f). For the pulses it is the power of the Raman beams. With 10 percent too much ⟨n⟩ of the pulses on |1,−1⟩ rises by a factor of <!--v:err_area-->1.5<!--/v-->.

A control loop thus acts in three places. It holds the control and the repumper of the clock pair within 5 percent of each other, the field of the stretched pair within 10 mG, and the power of the Raman beams within 5 percent.
