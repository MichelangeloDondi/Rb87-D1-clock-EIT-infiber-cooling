# 41. Experimental sequences

<!-- begin nav -->
[← 40. Applications of the cooled cloud](../40_uses/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [42. Noise and its mitigation →](../42_noise/README.md)
<!-- end nav -->

The earlier chapters compute the parts of an experiment one by one. This chapter puts them into the order of a run, from the trap above the fiber to the last count. One table holds every output of the control system, from which the figures and a file for the controller are made. The chapter also computes two numbers that a sequence needs. These are the wait after the coils switch and the runs that a laboratory takes to find its settings.

A run takes <!--v:run_ms-->56<!--/v--> ms after the loading of the trap. The clock pair can cool as soon as the atoms arrive, while the field still settles. The stretched pair waits for <!--v:wait_1-->7<!--/v--> time constants of the coils. From errors in every parameter a laboratory with 10⁴ atoms in a run finds its settings with <!--v:tuning_runs-->10<!--/v--> runs, two scans of five values each.

## Sequence of one run

![The outputs of the control system during one run, from the molasses in the lattice to the two counts](images/fig1_run.png)

*__Fig. 41.1. Sequence of one run.__ Each row is an output of the control system, over its largest value. The five windows have times of their own, and the line below each title names the source of its duration. The loading of the trap before the first window takes a second, which is assumed.*

The lattice is on while the molasses cools, so that the atoms settle in its sites (Fig. 41.1a). A difference of the two lattice frequencies then moves it. It rises smoothly within 10 ms to <!--v:top_MHz-->1.32<!--/v--> MHz, which is 0.7 m/s, and falls to zero within 0.2 ms at the end. This keeps the atoms cold if a surface reflects a small part of a lattice beam ([chapter 20](../20_transport/README.md#stray-reflection-of-a-lattice-beam)). After <!--v:transport_ms-->23.7<!--/v--> ms the atoms rest inside the core. The field along the fiber is switched at the start of this motion.

The cooling is one switch of the light. The laser, the two drives of the EOM and the AOM of the returned light go on together, and their frequencies and powers stay constant for 10 ms. A program of the light replaces this switch by a ramp of the power and the frequency of the tones ([chapter 38](../38_changing_light/README.md)).

The order in which the light is switched off at the end determines the final sublevel of the atoms. The first drive of the EOM falls to zero within 20 µs and takes the probe away. The dark state then turns into |1,−1⟩ without a photon. The control and the pump stay on for 200 µs and empty the other sublevels ([chapter 30](../30_thermometry_claims/README.md#the-sequence-of-one-run)).

The train of Raman pulses follows, with three detunings in each of its sixteen cycles ([chapter 35](../35_repeated_pulses/README.md)). The lattice is then switched off for the two counts. The first one gives the atoms that the train has moved to F = 2, and the second one all the atoms.

## The field before the cooling

![The mean axial occupation of both pairs against the wait between the switching of the coils and the start of the cooling](images/fig2_settling.png)

*__Fig. 41.2. The wait for the field.__ The estimate of ⟨n⟩ ([chapter 32](../32_free_tones/APPENDIX.md#a-the-estimate)) for (a) the clock pair and (b) the stretched pair, in the light of the EOM, against the time between the switching of the coils and the start of the cooling. The error of the field decays with the time constant of the coils and of the currents in the chamber. The dashed line is a steady field.*

The clock pair needs no wait (Fig. 41.2a). Its two sublevels move together, by 4.5 kHz at most between zero field and 4.4 G. ⟨n⟩ stays within <!--v:clock_change-->5<!--/v--> percent of <!--v:steady_clock-->0.014<!--/v--> when the coils switch at the start of the cooling itself.

The transition of the stretched pair moves by 1.4 kHz/mG and by 70 MHz over its 50 G (Fig. 41.2b). With a time constant of 1 ms ⟨n⟩ comes within 10 percent of that in a steady field after a wait of <!--v:wait_ms_1-->6.7<!--/v--> ms. The error of the field is then <!--v:wait_error_1-->63<!--/v--> mG and disappears during the first milliseconds of the cooling. With 3 ms the wait is <!--v:wait_ms_3-->24<!--/v--> ms, longer than the transport. The coils, their supply and the metal around the fiber should therefore settle with a time constant below <!--v:tau_max-->3.0<!--/v--> ms.

## Tuning procedure

![The mean axial occupation of simulated laboratories at the start and after each of four scans, for one, three and ten runs in each point](images/fig3_tuning.png)

*__Fig. 41.3. Tuning with counting noise.__ The estimate of ⟨n⟩ for 24 simulated laboratories for each pair, at the start and after each scan of five values (median and 68 percent of them). Every parameter of the light starts with an error. The dashed line is the design.*

Each laboratory starts with an error in every parameter of its light. The rms values are 2 MHz for the laser, 10 percent for its power and 15 kHz for the first drive ([Appendix C](APPENDIX.md#c-the-simulated-laboratories)). The median of ⟨n⟩ is then <!--v:start_clock-->0.030<!--/v--> for the clock pair and <!--v:start_stretched-->0.013<!--/v--> for the stretched pair. The laboratory measures ⟨n⟩ with the train at five values of a parameter, sets it to the lowest point and continues with the next one.

One scan of the power brings the medians to <!--v:first_1_clock-->0.018<!--/v--> and <!--v:first_1_stretched-->0.0077<!--/v-->. After one of the first drive they are <!--v:second_1_clock-->0.016<!--/v--> and <!--v:second_1_stretched-->0.0076<!--/v-->, within <!--v:near_1_clock-->17<!--/v--> and <!--v:near_1_stretched-->18<!--/v--> percent of the designs. This scan puts back the two-photon resonance, which errors of the drive and of the field have moved. The scans with half the steps narrow the spread further.

One run in each point is enough. With 10⁴ atoms it counts about <!--v:counted-->190<!--/v-->, which gives ⟨n⟩ of the clock pair within <!--v:count_error-->11<!--/v--> percent, less than the differences between the points. Ten runs in each point lead to the same medians. The ten runs of two scans take about ten seconds, so that a laboratory can repeat them after a drift.

## Storage, release and heating

![The outputs after the collection for the storage of light, for the writing of one pulse and for the release with three pulses](images/fig4_others.png)

*__Fig. 41.4. Other sequences after the same cooling.__ (a) Three pulses of light stored for 10 ms each in one cloud. (b) The writing of a pulse. (c) The release into the guide of one beam, with three pulses of an interferometer.*

The uses of [chapter 40](../40_uses/README.md) begin with the same phases. For the storage of light the field moves to the value at which circular lattice light leaves the clock pair without a light shift ([chapter 39](../39_circular_lattice/README.md)), and it settles. The control light is on when the signal pulse enters. It is switched off while the pulse is inside the cloud and on again for the readout (Fig. 41.4b). A pulse of a few photons leaves the cloud as it is, so that one cloud stores many pulses in turn.

For the release one lattice beam is lowered within 5 ms, and the other one stays as the guide. The difference of the two frequencies rises at 18 kHz per millisecond, so that the lattice falls with the atoms. Three pulses of 20, 40 and 20 µs then split, turn and join them.

The rate of heating takes the sequence of the thermometry with a wait of 100 ms in the lattice after the collection. Runs with and without the wait alternate, so that slow drifts divide out.

## Pulses from a second laser

The pulses that measure ⟨n⟩ take light far below the D2 line. A second laser <!--v:far_GHz-->500<!--/v--> GHz below it supplies them. It needs no lock, since a drift of 1 GHz changes the strength of a pulse by 0.2 percent. An atom scatters into F = 2 with a probability of <!--v:far_other-->0.02<!--/v--> percent in each pulse.

![The lines of the two beams of the pulses, their strength and light shift against the polarization, the atoms that a train counts against its length, and the mean axial occupation after cooling](images/fig5_pulses.png)

*__Fig. 41.5. The pulses of a second laser.__ (a) The lines of the two beams. The arrow joins the pair in two-photon resonance. (b) The Rabi frequency of a pulse for two beams with opposite circular parts and the light shift for equal ones, in units of the largest Rabi frequency Ω₀. (c) The atoms in n = 1 that a train counts against its length, with this laser and with the light of the lattice. (d) ⟨n⟩ of the clouds after cooling by pulses and by EIT.*

One beam enters at each end of the fiber. The first one passes an EOM driven near the ground splitting, and an AOM in each beam gives them different frequencies. One sideband of the first beam and the second beam are then the only pair in two-photon resonance (Fig. 41.5a). The pulse has the same strength along the whole cloud.

Two linear polarizations at right angles give the largest Rabi frequency Ω₀ and shift the transition by <!--v:far_shift-->0.05<!--/v--> Ω₀ (Fig. 41.5b, [Appendix D](APPENDIX.md#d-the-polarization-of-the-pulses)). Two equal circular ones give Ω₀ as well, but shift it by <!--v:far_shift_circular-->1.9<!--/v--> Ω₀. The opposite circular polarizations that cool the clock pair drive no transition of the measurement. The pulses therefore have their own wave plates and join the cooling light at a beam splitter in front of each end.

The light of the lattice can also drive the pulses, with a modulator in one of its beams or with a crossed second beam at 1064 nm. This has cooled a cesium atom in a cavity [1]. At this wavelength <!--v:vector-->2<!--/v--> percent of the light shift couples the two hyperfine levels. With 100 mW in the resonant line ([chapter 45](../45_lattice_light/README.md)) a train counts <!--v:train_1064-->92<!--/v--> percent of the atoms in n = 1 within 8 ms. The second laser does it in <!--v:train_ms_780-->0.9<!--/v--> ms with <!--v:far_uW-->170<!--/v--> µW in each beam (Fig. 41.5c).

The pulses also cool, with pumping light from the cooling laser (Fig. 41.5d). They act on |1,0⟩ → |2,0⟩. The pumping light is linearly polarized, for which |1,0⟩ is dark on F = 1 → F′ = 0. A cycle holds a pulse of <!--v:far_pulse-->18<!--/v--> µs, with <!--v:cool_mW_20-->0.64<!--/v--> to <!--v:cool_mW_10-->0.74<!--/v--> mW in each beam, and <!--v:far_pump-->4<!--/v--> µs of pumping light. The clouds reach <!--v:far_20-->0.0035<!--/v--> at 20 dB and <!--v:far_10-->0.0048<!--/v--> at 10 dB, compared with <!--v:far_eit_20-->0.023<!--/v--> and <!--v:far_eit_10-->0.053<!--/v--> for the clock pair of EIT cooling. A wave plate turns between the two methods.

## One laser for the cooling and the pulses

![The photons of a Raman pulse from the cooling laser, its strength against the position of the mirror, the reading of cooled clouds and the cooling by such pulses](images/fig6_one_laser.png)

*__Fig. 41.6. The cooling laser as Raman light.__ (a) The photons that an atom scatters in the pulse of the measurement, against the distance of the laser from the D2 line. The dash-dotted line belongs to two beams of one line each. The gray line marks <!--v:one_GHz-->34<!--/v--> GHz, which the other panels use. (b) The strength of the pulse against the position of the returning mirror. (c) What the sidebands read for clouds of the clock pair, cooled in light of each purity. (d) ⟨n⟩ of clouds cooled by pulses of this light, beside those of pulses 500 GHz below the line and of light from the cooling laser through AOMs, 3.4 GHz from the line.*

After the cooling the laser can step <!--v:one_GHz-->34<!--/v--> GHz down and give the pulses itself. Each line of the returned beam then lies the ground splitting above the next lower line of the forward one, and all these pairs drive the transition together. An atom scatters <!--v:one_photons-->0.0096<!--/v--> photons with half of the light returned and <!--v:one_photons_tenth-->0.016<!--/v--> with a tenth (Fig. 41.6a).

The sum over the pairs depends on the phase of the returned modulation at the atoms ([Appendix E](APPENDIX.md#e-the-raman-light-of-one-modulated-laser)). It repeats when the mirror or the atoms move by <!--v:one_period-->2.1<!--/v--> cm (Fig. 41.6b), so that the transport has to end where the pulse is strongest.

The light also shifts the two sublevels against each other, by <!--v:one_shift-->0.79<!--/v--> times the Rabi frequency. With a drive that follows <!--v:one_follow-->0.6<!--/v--> of this shift the sidebands give ⟨n⟩ of the cooled clouds within <!--v:one_gap-->5<!--/v--> percent of the measurement with the second laser (Fig. 41.6c).

These pulses cool as well (Fig. 41.6d). In pure light those on |1,−1⟩ reach <!--v:one_end_pure_half-->0.0015<!--/v--> and those on |1,0⟩ <!--v:one_zero_pure_half-->0.0046<!--/v-->. Their pumping light has a frequency of its own for each circular polarization, which one forward beam cannot give.

Through AOMs the cooling laser gives one line in each beam ([chapter 33](../33_aom_light/README.md)). Halfway between the two ground levels this light lies <!--v:near_GHz-->3.4<!--/v--> GHz from the D2 line, and an atom scatters <!--v:near_photons_low-->0.014<!--/v--> to <!--v:near_photons_high-->0.021<!--/v--> photons in each pulse. The pulses on |1,−1⟩ then reach <!--v:near_end_pure-->0.0024<!--/v--> in pure light, and those on |1,0⟩ <!--v:near_zero_pure-->0.0055<!--/v--> and at 10 dB <!--v:near_zero_10-->0.0083<!--/v-->. [Chapter 37](../37_best_scheme/README.md#the-same-conditions-for-both-methods) compares them with EIT cooling.

## File for the control system

The table of a sequence holds the time, the value and the length of the ramp of each change of an output, as CSV or as JSON.

```bash
python tools/sequence.py measurement_red run.csv
```

The tool also checks each sequence. No output may change during its own ramp, and every time lies on a grid of 0.1 µs. The [appendix](APPENDIX.md) lists what the control system has to provide, and the [validation](VALIDATION.md) compares the table with the light of the clouds of the model.

## References

1. A. D. Boozer, A. Boca, R. Miller, T. E. Northup, and H. J. Kimble, Phys. Rev. Lett. **97**, 083602 (2006).
