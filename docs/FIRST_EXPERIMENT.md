# The first experiment

[← README](../README.md) · [Measurement](MEASUREMENT.md) · [Implementations](IMPLEMENTATIONS.md) · [Index](INDEX.md)

This page gathers what the study predicts for a first experiment. One laser at 780 nm with one EOM and one AOM cools the clock pair |1,−1⟩, |2,+1⟩ in a field near 4 G. A second EOM in one lattice beam makes the Raman pulses that read the axial motion. The page gives ⟨n⟩ for each condition of the apparatus. It then follows the atoms from the molasses to the counts, and orders the measurements by what they decide.

## The conditions of the apparatus

![The mean axial occupation of the clock pair when one condition of the apparatus changes and when several do, with the light optimized for each condition and in the settings of the ideal conditions](../images/first.png)

*__Fig. 1. The clock pair in the apparatus.__ ⟨n⟩ with the light optimized for each condition (filled) and in the settings of the ideal conditions, where the tones follow the two resonances (open). The upper rows change one condition at a time. The bars span five sets of phases of the guided modes, or all launches of the two cooling beams for 1 percent in LP₀₂. The gray rows change several conditions at once. The whole runs also hold 10⁴ atoms, a lattice that heats and elliptical lattice light. The dashed line marks ⟨n⟩ = 0.1.*

In ideal conditions the atoms that stay trapped end at ⟨n⟩ = <!--v:fair_ideal_cn-->0.016<!--/v-->. An interferometer has most of its gain at 0.1 ([applications](APPLICATIONS.md#gain-from-axial-cooling)), so that this value makes a first aim. Impure light needs its own settings. At an extinction ratio of 10 dB those of the ideal conditions leave <!--v:first_kept_10-->0.16<!--/v-->, and the best ones reach <!--v:fair_dB10_cn-->0.053<!--/v-->.

The launch of the two cooling beams matters as much. They run in opposite directions, and every higher mode of the core gives them different profiles. The light shifts that hold the two-photon resonance across the core then no longer fall together ([chapter 19](../chapters/19_guided_mode/README.md#the-launch-of-the-two-cooling-beams)). With 1 percent of every beam in LP₀₂ ⟨n⟩ lies between <!--v:launch_sums_cn_low-->0.020<!--/v--> and <!--v:launch_sums_cn_high-->0.094<!--/v-->. Centered Gaussian beams of 18.4 µm put <!--v:launch_gauss_other-->1.1<!--/v--> percent of the guided light into higher modes. They give between <!--v:launch_gauss_low-->0.027<!--/v--> and <!--v:launch_gauss_high-->0.048<!--/v--> over five sets of the phases between the modes. A round iris in front of each launch lens leaves <!--v:launch_iris_other-->0.16<!--/v--> percent there, and the pair ends at <!--v:launch_iris_mean-->0.019<!--/v--> on average. A cooling beam whose focus lies 2 µm from the axis of the core gives <!--v:launch_beside_low-->0.024<!--/v--> to <!--v:launch_beside_high-->0.039<!--/v-->. Over 32 likely sets of conditions with irises the median is <!--v:launch_sets_iris-->0.051<!--/v-->, and 68 percent of them lie between <!--v:launch_sets_from-->0.038<!--/v--> and <!--v:launch_sets_to-->0.067<!--/v--> ([chapter 47](../chapters/47_launch/README.md#the-likely-sets-of-conditions)).

With a quarter of the light returned ⟨n⟩ is <!--v:first_20-->0.029<!--/v--> at 20 dB and <!--v:first_10-->0.063<!--/v--> at 10 dB. It reaches <!--v:first_6-->0.11<!--/v--> at 6 dB. A field of 25 G lowers the values in impure light, to <!--v:fair_dB10_ch-->0.028<!--/v--> at 10 dB with half of the light returned ([chapter 14](../chapters/14_polarization/README.md#the-field-as-a-remedy)). It takes stronger coils.

## Atom number from the molasses to the detection

![The share of the atoms of the molasses that is left after each step of a run, and the mean axial occupation after each step](../images/ledger.png)

*__Fig. 2. The atoms of one run__ of [`experiment.py`](TESTING.md#simulation-of-the-experiment) in light of 20 dB, with 10⁴ atoms in the core. (a) The share of the molasses that is left after each step. The numbers give the part of the step before. A sweep over one sideband moves atoms to F = 2, where they are counted. (b) ⟨n⟩ of the atoms after each step (filled), and from the counts before their correction (open).*

The moving lattice captures <!--v:run_captured-->0.22<!--/v--> percent of the molasses. The later steps keep nearly all of these atoms, so that 10⁴ atoms in the core take <!--v:run_molasses-->4.6 × 10⁶<!--/v--> atoms above the fiber. They arrive in <!--v:run_ms-->24<!--/v--> ms, at <!--v:run_across-->101<!--/v--> µK across the core and with ⟨n⟩ = <!--v:run_level-->1.0<!--/v-->. The clouds of the other chapters start warmer, at 200/30 µK. Those of chapters 8 to 10 also leave out the part of a thermal distribution that no trap holds ([which atoms](LIMITATIONS.md#cloud-selection-in-chapters-8-to-10)). That selection has no place in a run.

After 10 ms of cooling ⟨n⟩ is <!--v:run_n_20-->0.045 ± 0.002<!--/v--> at 20 dB and <!--v:run_n_10-->0.086 ± 0.002<!--/v--> at 10 dB. The two sidebands read <!--v:run_read_20-->0.039 ± 0.002<!--/v--> and <!--v:run_read_10-->0.068 ± 0.003<!--/v-->, since they favor cold atoms. The model corrects this with a factor from the clouds of 24 other apparatus, which scatters by <!--v:run_spread-->6<!--/v--> percent among them ([chapter 45](../chapters/45_lattice_light/VALIDATION.md#e-the-sweeps-in-a-whole-run)). It is <!--v:run_factor_20-->1.11<!--/v--> at 20 dB and <!--v:run_factor_10-->1.25<!--/v--> at 10 dB, and the readings become <!--v:run_true_20-->0.043 ± 0.002<!--/v--> and <!--v:run_true_10-->0.085 ± 0.004<!--/v-->. In runs with one atom in a site the corrected readings are <!--v:run_off_20-->16 ± 7<!--/v--> and <!--v:run_off_10-->10 ± 5<!--/v--> percent too high, so that the factor is uncertain by about 15 percent.

Three kinds of uncertainty stay apart on these pages. The error after a value is the statistical error of the simulated atoms. The counts of an experiment add their own ([chapter 45](../chapters/45_lattice_light/README.md#the-reading)). The unknown conditions of the apparatus weigh most: over 32 likely sets of them ⟨n⟩ lies between <!--v:fair_from_cn-->0.041<!--/v--> and <!--v:fair_to_cn-->0.085<!--/v--> in 68 percent of the cases, for the best launch.

## Order of the measurements

![The chain of experimental steps from the atoms above the fiber to an interferometer and a memory](../images/steps.png)

*__Fig. 3. The experimental steps__ and where each of them stands.*

Each step tests one part of the prediction.

1. The atoms that arrive in the core are counted against the speed of the lattice. At 0.7 m/s <!--v:run_carried-->98<!--/v--> percent of them should arrive ([chapter 20](../chapters/20_transport/README.md)).
2. The iris of each launch lens is set, and two scans bring each beam to the axis of the core ([chapter 47](../chapters/47_launch/README.md#alignment-of-the-launch)). Near-field images at both ends show the modes that remain, and a polarizer gives the extinction ratio. With the returned light and the number of atoms they give the ⟨n⟩ of optimized light within about <!--v:law_near-->15<!--/v--> percent, by [the empirical formula of chapter 24](../chapters/24_tolerances/README.md#empirical-formula-for-a-measured-apparatus).
3. The two Raman sidebands are read without cooling. Their distance gives the depth of the lattice, and their ratio should give ⟨n⟩ = <!--v:run_level-->1.0<!--/v-->.
4. The same reading after a wait in the dark gives the heating by the lattice. With 28 quanta per second ⟨n⟩ of the cooled atoms rises by 0.28 in 10 ms of darkness, and by <!--v:run_rise-->0.0035<!--/v--> under the cooling light. With 10⁴ atoms the collisions raise this slope to <!--v:run_slope_hit-->41<!--/v--> per second, which clouds with fewer atoms tell apart.
5. The light is optimized for the measured returned light, purity and number of atoms. Left at the settings of the ideal conditions it gives a median ⟨n⟩ of <!--v:left_median-->1.8<!--/v--> over 32 likely sets of conditions ([chapter 24](../chapters/24_tolerances/README.md#unmeasured-properties-of-the-apparatus)).
6. This light is set with a scan of the laser power and one of the first drive of the EOM ([chapter 41](../chapters/41_sequences/README.md#finding-the-settings)). ⟨n⟩ and the number of the atoms are read against the time. The model expects the cloud within 0.01 of its final ⟨n⟩ after 3 ms.
7. A weak further tone changes the light shift of the pair, and the probe follows it on the axis. ⟨n⟩ of the moving atoms should rise fourfold with a few microwatts, while an atom at rest on the axis would stay cold ([chapter 43](../chapters/43_claims/README.md#the-motion-across-the-core)).

One command finds the light of step 5, here for 35 percent of the light returned, 20 dB and 10⁴ atoms ([simulation of one apparatus](TESTING.md#simulation-of-one-apparatus)):

```bash
.venv/bin/python simulate.py --returned 0.35 --purity 20 --partners 1.4 --optimize
```

A reading near <!--v:run_n_20-->0.045 ± 0.002<!--/v--> at 20 dB would agree with the model for these conditions. A value above 0.1 has three likely causes. Light in higher modes calls for other irises or a launch closer to the axis. For impure light a field of 25 G or independent tones help. Against the heating both lattice beams come from one laser over equal paths ([chapter 42](../chapters/42_noise/README.md)). [Implementations](IMPLEMENTATIONS.md) names what each remedy adds to the setup.

## Sources of the numbers

One command prints the file that holds each number of a page, and the command that computes this file:

```bash
.venv/bin/python sources.py docs/FIRST_EXPERIMENT.md
```

The whole run of Fig. 2 takes three to four minutes on a laptop with 960 atoms ([`experiment.py`](TESTING.md#simulation-of-the-experiment)), and a cloud under one changed condition about a minute ([`simulate.py`](TESTING.md)):

```bash
.venv/bin/python experiment.py --purity 10
```
