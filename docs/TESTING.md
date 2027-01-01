# Testing the simulation

[← README](../README.md) · [Index](INDEX.md) · [Assumptions and their weight](LIMITATIONS.md#main-assumptions)

This page tests the model of the study, from one command that takes a minute to second programs and published experiments. [Start here](../START_HERE.md#running-the-checks) installs the four packages that it needs.

![The five steps of the model, from the light to the mean axial occupation of the cloud, each with its equation and its files](../images/model.png)

*__Fig. 1. The model.__ The light, the atom and the lattice site give the couplings of an atom at every distance from the axis. Each atom then crosses the core as a quantum trajectory, and the mean over a thermal cloud is ⟨n⟩. Every step names its equation and its files in [`core/`](../core/README.md).*

## Simulation of one apparatus

```bash
.venv/bin/python simulate.py --purity 10
```

The program cools a cloud with the light of one laser, one EOM and one AOM, here at an extinction ratio of 10 dB. It prints the lattice, an estimate, the cloud and the value of the study for the same case:

```text
scheme     clock pair of the D2 line, one laser with an EOM and an AOM
lattice    1064 nm, 0.5 W in each beam: depth 537 uK, axial frequency 301 kHz
light      extinction ratio of 10 dB, a returned fraction of 0.5
atoms      from 200 uK across and 30 uK along the fiber, 0 partners in a site
estimate   <n> = 0.048
cloud      <n> = 0.055 +- 0.002 from 440 atoms
           4.2 percent of them lost, 96 percent of the others in n = 0
time (ms)     0.1     0.3       1       2       3       5       7      10
<n>             2     1.4    0.65    0.28    0.14   0.069    0.06    0.05
chapter 14 <n> = 0.053 +- 0.0005 for the same case, from 17600 atoms
```

The estimate takes seconds and comes from the rates between the axial levels, averaged over the orbits. On a laptop with eight processes the whole command takes one to three minutes. The cloud follows each atom as a quantum trajectory, so that its error is statistical. Four times as many atoms halve it (`--atoms 1760`).

![The mean axial occupation of sixteen clouds from the estimate, from the program and from the study](../images/examples.png)

*__Fig. 2. Sixteen commands__ and what they give. The estimate and the cloud are those of the program. The value of the study for the same case comes from [chapter 14](../chapters/14_polarization/README.md#optimized-light-at-each-purity).*

Every option changes one condition of the light, of the apparatus or of the atoms, and `--help` lists them. With `--optimize` the program searches every setting of the light again for the new condition, as the study does before it compares two schemes. With a quarter of the light returned the pair reaches <!--v:ex_held-->0.037 ± 0.002<!--/v--> with the light of the study and <!--v:ex_again-->0.019 ± 0.001<!--/v--> after the search. [Chapter 16](../chapters/16_light_powers/README.md#the-returned-light) gives <!--v:ex_quarter-->0.019 ± 0.001<!--/v--> for this case, from other atoms.

Four options take the measured properties of an apparatus: `--returned` for the returned light, `--purity` for its extinction ratio, `--second-mode` for the percent of the light in LP₀₂ and `--partners` for the other atoms in a site. With `--optimize` one command then tests [the empirical formula](../chapters/24_tolerances/README.md#empirical-formula-for-a-measured-apparatus) for any apparatus.

An apparatus with other parts takes other light. This command searches it for an acousto-optic modulator that is driven between 60 and 100 MHz:

```bash
.venv/bin/python simulate.py --aom 60 100 --optimize --tones
```

`--tones` prints the frequency, the power and the polarization of every tone. It then prints what the laboratory sets, here for the design to build now:

```text
in the laboratory:
  the laser                155.8 MHz below the line F = 2 to F' = 3 of the free atom
  first drive of the EOM   7101.6 MHz, modulation index 0.304 (F = 1 repumper)
  second drive of the EOM  6578.8 MHz, modulation index 0.077 (dark-state pump)
  the AOM                  133.5 MHz in two passes, where 0.5 of the forward power returns
  the field                4.39 G along the fiber
```

## Test of the optimum

A search ends in the nearest minimum, so that its result depends on the settings that it starts from. This command looks for a lower minimum than that of the light of the study:

```bash
.venv/bin/python simulate.py --purity 10 --elsewhere
```

It tries 1024 other settings anywhere in their range and searches from the best three that lie apart:

```text
estimate   <n> = 0.048
elsewhere  1024 other settings tried, of which 784 cool. Searches from the best 3 of them end at
           <n> = 0.046, 0.059, 0.06
           The lowest end lies 5 percent below the estimate above: --settings '[1.2722, -0.8077, 34.0059, -125.9625, -684.2199, 38.184, -16.2545, 0.1181]'
```

The sixth of these settings is a field of 38 G. A lower end is a reason to follow its light with a cloud. With these `--settings` the cloud reaches 0.053 ± 0.002, the same as the light of the study.

Three searches that end no lower say little about other light. In a field of 25 G the estimate falls to 0.025 (`--high-field`), and none of the three finds this minimum. The [validation of chapter 14](../chapters/14_polarization/VALIDATION.md#e-searches-from-other-settings) holds six such searches for each configuration, and others that start from further fields and pumps. They found the minimum of [the light for 25 G](../chapters/14_polarization/README.md#impure-light-in-a-stronger-field).

## Simulation of the experiment

```bash
.venv/bin/python experiment.py
```

The program follows the same atoms from the molasses to the counts, as in [one run of the experiment](MEASUREMENT.md#one-run-of-the-experiment). The moving lattice carries them into the core, where the light of one laser with an EOM and an AOM cools them for 10 ms. With one drive of the EOM off, this light collects them in |1,−1⟩. A [modulator in one lattice beam](../chapters/45_lattice_light/README.md#in-a-lattice-beam) then moves atoms to F = 2 on the red or on the blue sideband:

```text
transport  0.22 percent of the molasses is captured, and 98 percent of these atoms arrive in 24 ms
           at 100 uK across and 18 uK along the fiber, <n> = 1.0
cooling    <n> = 0.041 +- 0.005 after 10 ms, from 960 atoms
           97 percent of them are then collected in |1,-1>
counts     percent in F = 2 after a sweep   red    blue    none
           at once                        2.37   27.1    0.30
           after a wait of 10 ms          7.96   29.4    0.30
analysis   <n> = 0.042 +- 0.01 at the end of the cooling, from these counts
corrected  <n> = 0.047 +- 0.01 with the factor 1.11 of the model for this light
```

A quarter of the cooling light returns, the field scatters by 10 mG from run to run, and an atom shares its site with 1.4 others. The noise of the lattice phase adds 28 quanta per second, as measured in [a conveyor belt](../chapters/45_lattice_light/README.md#cooling-with-the-same-beam). Options change the extinction ratio, the partners, the heating and the scatter of the field.

Let N<sub>r</sub> and N<sub>b</sub> be the counts in F = 2 after a sweep over the red and over the blue sideband, and N₀ those without a sweep. For a thermal cloud they give

```math
\langle n\rangle = \frac{N_\mathrm{r} - N_0}{N_\mathrm{b} - N_\mathrm{r}}, \qquad (1)
```

for any share of the atoms that a sweep moves. The lattice heats the atoms until the sweep. Runs that wait 10 ms before it measure this heating, and a straight line gives ⟨n⟩ at the end of the cooling.

![The mean axial occupation of the simulated atoms during the cooling for three extinction ratios, the atoms counted in F = 2 after each sweep, and the mean axial occupation from the counts against that of the atoms](../images/experiment.png)

*__Fig. 3. The experiment with simulated atoms,__ <!--v:run_atoms-->18432<!--/v--> in each case. (a) ⟨n⟩ during the cooling for three extinction ratios. (b) The atoms counted in F = 2 after a sweep over each sideband, at once (filled) and after a wait of 10 ms (open). (c) ⟨n⟩ of Eq. (1) against that of the atoms, with 1.4 partners in a site (filled) and without (open). The colors are those of (a).*

At 20 dB the atoms reach ⟨n⟩ = <!--v:run_n_20-->0.045 ± 0.002<!--/v-->, and the counts give <!--v:run_read_20-->0.039 ± 0.002<!--/v-->. At 15 dB the two values are <!--v:run_n_15-->0.049 ± 0.002<!--/v--> and <!--v:run_read_15-->0.045 ± 0.002<!--/v-->, and at 10 dB <!--v:run_n_10-->0.086 ± 0.002<!--/v--> and <!--v:run_read_10-->0.068 ± 0.003<!--/v-->.

The value from the counts is too low for two reasons. The sweep acts on |1,−1⟩ alone, and the atoms of higher levels are more often in other sublevels. It also moves an atom with three quanta <!--v:run_three-->1.7<!--/v--> times as often as one with a single quantum, and collisions leave such atoms. With one atom in a site the counts give <!--v:run_read_20_alone-->0.033 ± 0.002<!--/v--> for ⟨n⟩ = <!--v:run_n_20_alone-->0.032 ± 0.001<!--/v--> at 20 dB, and <!--v:run_read_10_alone-->0.062 ± 0.003<!--/v--> for <!--v:run_n_10_alone-->0.070 ± 0.001<!--/v--> at 10 dB. With partners a model factor corrects them to <!--v:run_true_20-->0.043 ± 0.002<!--/v--> and <!--v:run_true_10-->0.085 ± 0.004<!--/v--> ([chapter 45](../chapters/45_lattice_light/VALIDATION.md#e-the-sweeps-in-a-whole-run)). [The measurement](MEASUREMENT.md#second-reading-and-statistical-claims) compares this ratio with two that need no factor.

## Minimal program

[`minimal.py`](../minimal.py) solves the smallest version of the problem with NumPy alone and without `core/`. An atom of three levels oscillates in a harmonic site, and 80 lines hold its master equation, the stationary state and the cooling:

```bash
.venv/bin/python minimal.py
```

![The stationary occupation against the detuning with the limit of EIT cooling, and the cooling at the optimum of chapter 1, from minimal.py and from the study](../images/minimal.png)

*__Fig. 4. EIT cooling from 80 lines.__ (a) The stationary ⟨n⟩ against the detuning of the control, with the limit of [Eq. (T.27)](../theory/cooling_rates.md#t11-cooling-condition-and-cooling-limit). The recoil of the photons keeps ⟨n⟩ above it. (b) The cooling at the optimum of [chapter 1](../chapters/01_three_level/README.md) from the start at 100/15 µK, with the model of the chapter.*

At this optimum both programs give the stationary value <!--v:ex_minimal-->8.4 × 10⁻⁵<!--/v-->.

## Second programs and published experiments

![The values of second calculations against those of the study, and the model over the measured values of nine published quantities](../images/tests.png)

*__Fig. 5. Two kinds of tests.__ (a) Every ⟨n⟩ of a second program against that of the study, and for the two-level atom the share of atoms that a sweep transfers. The band spans 20 percent. (b) The model over the measurement for nine published quantities. The blue bars hold the range of the model where a parameter is open, for the three-dimensional lattice its standard error, and the gray boxes the error of the measurement where it is stated.*

The second programs share only the measured constants with the study, or take one step in another way:

- *Wave functions* describe the whole motion of an atom in three dimensions. The study moves it across the core on a classical orbit. For EIT cooling the ratio of the two values of ⟨n⟩ is <!--v:wave_ratio-->0.99 ± 0.05<!--/v--> over <!--v:wave_cases-->39<!--/v--> sets of settings (chapters [14](../chapters/14_polarization/VALIDATION.md#d-the-motion-across-the-core-as-a-wave-function) and [39](../chapters/39_circular_lattice/VALIDATION.md#c-the-stretched-pair-in-two-other-programs)). [Chapter 36](../chapters/36_raman_cooling/README.md#tests-of-the-model) holds this test for the pulses.
- *Product states* build the atom from its nuclear and electronic spins, without the matrix elements of the study (chapters [14](../chapters/14_polarization/VALIDATION.md#c-the-trajectories) and [34](../chapters/34_cooling_channels/VALIDATION.md#c-the-shifting-tone)).
- The *density matrix* keeps every coherence that the pulses of [chapter 36](../chapters/36_raman_cooling/VALIDATION.md#b-one-atom-with-its-whole-density-matrix) leave out.
- A *two-level atom* on its orbit repeats the sweeps of [chapter 45](../chapters/45_lattice_light/VALIDATION.md).
- An *independent master equation* repeats [chapter 1](../chapters/01_three_level/VALIDATION.md#independent-code-and-published-results).

The model takes the light of each experiment as the paper states it, and no parameter is adjusted. It agrees with the measured fields without a light shift, with the coherence of atoms in a fiber and with the cooling of one ion in time. For Raman cooling in a fiber the pulses have the axial frequency. Over its values across the core the model spans the measurement. In a three-dimensional lattice ⟨n⟩ lies above the measured one, with overlapping errors. For one atom in a tweezer it lies below.

Two values of ⟨n⟩ disagree. In a two-dimensional lattice in free space ⟨n⟩ of the model is <!--v:ex_flat-->4 to 7<!--/v--> times the measured one. The experiment lowered its probe at the end and gives the value of the colder part of the cloud ([chapter 37](../chapters/37_best_scheme/VALIDATION.md#e-published-eit-cooling)). One ion had a much higher ⟨n⟩ than the model, which contains no heating by its trap ([chapter 1](../chapters/01_three_level/VALIDATION.md#independent-code-and-published-results)). EIT cooling inside a hollow-core fiber has no published measurement yet. The [measurements that test the model](MEASUREMENT.md) are the next step.

## Sources of the numbers

[`sources.py`](../sources.py) names the file of results behind every computed number of a page, and the command that computes this file:

```bash
.venv/bin/python sources.py docs/RESULTS.md 0.0049
```

```text
hed pair to 0.0064, and independent tones with one more bring them to  >0.0049<   [free_d1_shifted]
    chapters/34_cooling_channels/results/shifting.json
        cd chapters/34_cooling_channels && python run.py shifting
        one channel without and with a tone far below resonance that shifts the two sublevels apart:
        searches for one atom, at 20 dB and in a dense cloud, rates and clouds
```

The programs write these numbers into the pages, and a check refuses a page whose number differs from the results.

## Functions of the equations

[The model](MODEL.md) states every equation from the light to the mean over the cloud on one page, with the chapter that derives it and the function that computes it.

## Complete checks

```bash
.venv/bin/python run_checks.py
```

The checks recompute ⟨n⟩ at the stored optima, repeat the tests of `core/` and compare every page and figure with the results. They take between 20 minutes and an hour. `run_checks.py 14` runs those of one chapter. They also run on Linux and on Windows at every change of the repository. [Reproduction](REPRODUCTION.md) gives the time and the memory of a full computation of each chapter.

## Limits of the tests

The tests compare programs and published light. The atoms in the core and the light that reaches them have to be measured in the apparatus itself. [The open questions](OPEN_QUESTIONS.md#in-the-apparatus) begin with these measurements. [Limitations](LIMITATIONS.md#main-assumptions) gives the weight of each of them on ⟨n⟩, and [the approximations](LIMITATIONS.md#approximations-and-initial-temperatures) those of the model.
