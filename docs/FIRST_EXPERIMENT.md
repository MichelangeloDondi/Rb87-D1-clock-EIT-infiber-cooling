# The first experiment

[← README](../README.md) · [Measurement](MEASUREMENT.md) · [Implementations](IMPLEMENTATIONS.md) · [Index](INDEX.md)

This page gives the predictions of the study for a first experiment. One laser at 780 nm with one EOM and one AOM cools the clock pair |1,−1⟩, |2,+1⟩ in a field near 4 G. A second EOM in one lattice beam makes the Raman pulses that measure the axial motion. The page gives ⟨n⟩ for each condition of the apparatus. It then follows the atoms from the molasses to the counts, and gives the order of the measurements.

## The conditions of the apparatus

![The mean axial occupation of the clock pair when one condition of the apparatus changes and when several do, with the light optimized for each condition and in the settings of the ideal conditions](../images/first.png)

*__Fig. 1. The clock pair in the apparatus.__ ⟨n⟩ with the light optimized for each condition (filled) and in the settings of the ideal conditions, where the tones follow the two resonances (open). The upper rows change one condition at a time. The bars span five sets of phases of the guided modes, or all launches of the two cooling beams for 1 percent in LP₀₂. The gray rows change several conditions at once. The whole runs also hold 10⁴ atoms, a lattice that heats and elliptical lattice light. The dashed line marks ⟨n⟩ = 0.1.*

In ideal conditions the atoms that stay trapped reach ⟨n⟩ = <!--v:fair_ideal_cn-->0.016<!--/v-->. An interferometer already has most of its gain at ⟨n⟩ = 0.1 ([applications](APPLICATIONS.md#gain-from-axial-cooling)), which is the first aim of the experiment. Impure light requires other settings. At an extinction ratio of 10 dB those of the ideal conditions leave <!--v:first_kept_10-->0.16<!--/v-->, and the best ones reach <!--v:fair_dB10_cn-->0.053<!--/v-->.

The launch of the two cooling beams has an effect of the same size. They run in opposite directions, and every higher mode of the core gives them different profiles. The light shifts that hold the two-photon resonance across the core then no longer have the same profile ([chapter 19](../chapters/19_guided_mode/README.md#the-launch-of-the-two-cooling-beams)). With 1 percent of every beam in LP₀₂ ⟨n⟩ lies between <!--v:launch_sums_cn_low-->0.023<!--/v--> and <!--v:launch_sums_cn_high-->0.088<!--/v-->. Centered Gaussian beams of 18.4 µm put <!--v:launch_gauss_other-->1.1<!--/v--> percent of the guided light into higher modes. They give between <!--v:launch_gauss_low-->0.027<!--/v--> and <!--v:launch_gauss_high-->0.048<!--/v--> over five sets of the phases between the modes, and between 0.024 and 0.062 over five others ([chapter 19](../chapters/19_guided_mode/README.md#the-launch-of-the-two-cooling-beams)). A round iris in front of each launch lens leaves <!--v:launch_iris_other-->0.16<!--/v--> percent there, and the pair reaches <!--v:launch_iris_mean-->0.019<!--/v--> on average. A cooling beam whose focus lies 2 µm from the axis of the core gives <!--v:launch_beside_low-->0.024<!--/v--> to <!--v:launch_beside_high-->0.039<!--/v-->. Over 32 assumed sets of conditions with irises the median is <!--v:launch_sets_iris-->0.051<!--/v-->, and 68 percent of them lie between <!--v:launch_sets_from-->0.038<!--/v--> and <!--v:launch_sets_to-->0.067<!--/v--> ([chapter 47](../chapters/47_launch/README.md#statistics-over-the-likely-conditions)).

With a quarter of the light returned ⟨n⟩ is <!--v:first_20-->0.029<!--/v--> at 20 dB and <!--v:first_10-->0.063<!--/v--> at 10 dB. It reaches <!--v:first_6-->0.11<!--/v--> at 6 dB. A field of 25 G lowers the values in impure light, to <!--v:fair_dB10_ch-->0.028<!--/v--> at 10 dB with half of the light returned ([chapter 14](../chapters/14_polarization/README.md#impure-light-in-a-stronger-field)). It takes stronger coils, and ⟨n⟩ then depends more on the light in LP₀₂ ([Appendix 24E](../chapters/24_tolerances/APPENDIX.md#e-the-field-for-a-measured-apparatus)).

## Atom number from the molasses to the detection

![The share of the atoms of the molasses that is left after each step of a run, and the mean axial occupation after each step](../images/atom_number.png)

*__Fig. 2. The atoms of one run__ of [`experiment.py`](TESTING.md#simulation-of-the-experiment) in light of 20 dB, with 10⁴ atoms in the core. (a) The share of the molasses that is left after each step. The numbers give the part of the step before, and for the two sidebands the part of the atoms after the cooling. A sweep over one sideband moves atoms to F = 2, where they are counted. (b) ⟨n⟩ of the atoms after each step (filled), and from the counts before their correction (open).*

The moving lattice captures <!--v:run_captured-->0.22<!--/v--> percent of the molasses. The later steps keep nearly all of these atoms, so that 10⁴ atoms in the core take <!--v:run_molasses-->4.6 × 10⁶<!--/v--> atoms above the fiber. They arrive in <!--v:run_ms-->24<!--/v--> ms, at <!--v:run_across-->101<!--/v--> µK across the core and with ⟨n⟩ = <!--v:run_level-->1.0<!--/v-->. The clouds of the other chapters start at 200/30 µK. Those of chapters 8 to 10 also leave out the part of a thermal distribution that no trap holds ([which atoms](LIMITATIONS.md#cloud-selection-in-chapters-8-to-10)). A run of the experiment has no such selection.

After 10 ms of cooling ⟨n⟩ is <!--v:run_n_20-->0.045 ± 0.002<!--/v--> at 20 dB and <!--v:run_n_10-->0.086 ± 0.002<!--/v--> at 10 dB. While the light then collects the atoms in |1,−1⟩ for 220 µs, its photons and the heating of the lattice raise ⟨n⟩ (Fig. 2b). The two sidebands give <!--v:run_read_20-->0.039 ± 0.002<!--/v--> and <!--v:run_read_10-->0.068 ± 0.003<!--/v-->, since the atoms with a low occupation are more often in the sublevel that they address. The model corrects this with a factor from the clouds of 24 other apparatus, which scatters by <!--v:run_spread-->6<!--/v--> percent among them ([chapter 45](../chapters/45_lattice_light/VALIDATION.md#e-the-sweeps-in-a-whole-run)). It is <!--v:run_factor_20-->1.11<!--/v--> at 20 dB and <!--v:run_factor_10-->1.25<!--/v--> at 10 dB, and the readings become <!--v:run_true_20-->0.043 ± 0.002<!--/v--> and <!--v:run_true_10-->0.085 ± 0.004<!--/v-->. In runs with one atom in a site the corrected readings are <!--v:run_off_20-->16 ± 7<!--/v--> and <!--v:run_off_10-->10 ± 5<!--/v--> percent too high, so that the factor is uncertain by about 15 percent.

These pages give three kinds of uncertainty separately. The error after a value is the statistical error of the simulated atoms. The counts of an experiment add their own ([chapter 45](../chapters/45_lattice_light/README.md#the-reading)). The unknown conditions of the apparatus have the largest effect. Over 32 sets of them from assumed ranges ⟨n⟩ lies between <!--v:fair_from_cn-->0.042<!--/v--> and <!--v:fair_to_cn-->0.099<!--/v--> in 68 percent of the cases, for the best launch. Averaged over all launches it lies between <!--v:fair_launch_from-->0.069<!--/v--> and <!--v:fair_launch_to-->0.15<!--/v-->.

## Order of the measurements

![The chain of experimental steps from the atoms above the fiber to an interferometer and a memory](../images/steps.png)

*__Fig. 3. The experimental steps__ and the page that describes each of them.*

Each step tests one part of the prediction.

1. The atoms that arrive in the core are counted against the speed of the lattice. At 0.7 m/s <!--v:run_carried-->98<!--/v--> percent of them should arrive ([chapter 20](../chapters/20_transport/README.md)).
2. The iris of each launch lens is set, and two scans center each beam on the axis of the core ([chapter 47](../chapters/47_launch/README.md#alignment-of-the-launch)). Near-field images at both ends show the modes that remain, and a polarizer gives the extinction ratio. With the returned light and the number of atoms they give the ⟨n⟩ of optimized light within about <!--v:law_near-->15<!--/v--> percent, by [the empirical formula of chapter 24](../chapters/24_tolerances/README.md#empirical-formula-for-a-measured-apparatus).
3. The two Raman sidebands are measured without cooling. Their distance gives the depth of the lattice, and their ratio should give ⟨n⟩ = <!--v:run_level-->1.0<!--/v-->.
4. The same measurement after a wait in the dark gives the heating by the lattice. At the 28 quanta per second of another conveyor belt ([chapter 45](../chapters/45_lattice_light/README.md#cooling-with-the-same-beam)) ⟨n⟩ of the cooled atoms rises by 0.28 in 10 ms of darkness, and by <!--v:run_rise-->0.0035<!--/v--> under the cooling light. With 10⁴ atoms the collisions raise this slope to <!--v:run_slope_hit-->41<!--/v--> per second, which clouds with fewer atoms separate.
5. The light is optimized for the measured returned light, purity and number of atoms. Left at the settings of the ideal conditions it gives a median ⟨n⟩ of <!--v:left_median-->1.6<!--/v--> over 32 assumed sets of conditions ([chapter 24](../chapters/24_tolerances/README.md#unmeasured-properties-of-the-apparatus)).
6. Behind the fiber a photodiode measures the power of the returned light in every run. The drive power of the AOM holds it within 5 percent, or the first drive of the EOM follows its reading ([chapter 24](../chapters/24_tolerances/README.md#tuning-parameters-of-the-light)).
7. This light is set with a scan of the laser power and one of the first drive of the EOM ([chapter 41](../chapters/41_sequences/README.md#tuning-procedure)). ⟨n⟩ and the number of the atoms are measured against the time. In the model the cloud is within 0.01 of its final ⟨n⟩ after 3 ms.
8. A weak further tone changes the light shift of the pair, and the probe follows it on the axis. ⟨n⟩ of the moving atoms should rise fourfold with a few microwatts, while an atom at rest on the axis would stay cold ([chapter 43](../chapters/43_claims/README.md#the-motion-across-the-core)).

One command finds the light of step 5, here for 35 percent of the light returned, 20 dB and 10⁴ atoms ([simulation of one apparatus](TESTING.md#simulation-of-one-apparatus)):

```bash
.venv/bin/python simulate.py --returned 0.35 --purity 20 --partners 1.4 --optimize
```

The option `--second-mode` takes the share of LP₀₂ that the near-field images show.

A reading near <!--v:run_n_20-->0.045 ± 0.002<!--/v--> at 20 dB would agree with the model for these conditions. A value above 0.1 has three likely causes. The first is light in higher modes, which other irises or a launch closer to the axis reduce. The second is impure light. Independent tones lower ⟨n⟩ in it, and so does a field of 25 G where little light is in LP₀₂. At 10 dB a turn of the quarter-wave plate that crosses the polarization ellipses of the two beams lowers ⟨n⟩ by a quarter ([chapter 14](../chapters/14_polarization/README.md#impure-light-in-a-stronger-field)). The third is heating by the lattice, which is low when both beams come from one laser over equal paths ([chapter 42](../chapters/42_noise/README.md)). [Implementations](IMPLEMENTATIONS.md) names the devices that each remedy adds to the setup.

## Sources of the numbers

One command prints the file that holds each number of a page, and the command that computes this file:

```bash
.venv/bin/python sources.py docs/FIRST_EXPERIMENT.md
```

The whole run of Fig. 2 takes three to four minutes on a laptop with 960 atoms ([`experiment.py`](TESTING.md#simulation-of-the-experiment)), and a cloud under one changed condition about a minute ([`simulate.py`](TESTING.md)):

```bash
.venv/bin/python experiment.py --purity 10
```
