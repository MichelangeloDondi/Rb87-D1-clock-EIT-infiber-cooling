# Testing the simulation

[← README](../README.md) · [Index](INDEX.md) · [Assumptions and their weight](LIMITATIONS.md#main-assumptions)

This page tests the model of the study, from one command that takes a minute to second programs and published experiments. [Start here](../START_HERE.md#running-the-checks) installs the four packages that it needs.

![The five steps of the model, from the light to the mean axial occupation of the cloud, each with its equation and its files](../images/model.png)

*__Fig. 1. The model.__ The light, the atom and the lattice site give the couplings of an atom at every distance from the axis. Each atom then crosses the core as a quantum trajectory, and the mean over a thermal cloud is ⟨n⟩. Every step names its equation and its files in [`core/`](../core/README.md).*

## One command

```bash
.venv/bin/python simulate.py --purity 10
```

The program cools a cloud with the light of one laser, one EOM and one AOM, here at an extinction ratio of 10 dB. It prints the lattice, an estimate, the cloud and the value of the study for the same case:

```text
scheme     clock pair of the D2 line, one laser with an EOM and an AOM
lattice    1064 nm, 0.5 W in each beam: depth 537 uK, axial frequency 301 kHz
light      extinction ratio of 10 dB, a returned fraction of 0.5
atoms      from 200 uK across and 30 uK along the fiber, 0 partners in a site
estimate   <n> = 0.056 (5 s)
cloud      <n> = 0.064 +- 0.002 from 440 atoms in 124 s
           4.5 percent of them lost, 95 percent of the others in n = 0
time (ms)     0.1     0.3       1       2       3       5       7      10
<n>             2     1.5    0.78    0.34    0.18   0.085   0.062   0.064
chapter 14 <n> = 0.064 +- 0.0008 for the same case, from 26400 atoms
```

The estimate takes seconds and comes from the rates between the axial levels, averaged over the orbits. The cloud follows each atom as a quantum trajectory, so that its error is statistical. Four times as many atoms halve it (`--atoms 1760`).

![The mean axial occupation of fourteen clouds from the estimate, from the program and from the study, with the time that each command takes](../images/examples.png)

*__Fig. 2. Fourteen commands__ and what they give on a laptop with eight processes. The estimate and the cloud are those of the program. The value of the study for the same case comes from [chapter 14](../chapters/14_polarization/README.md#every-configuration-optimized-alike).*

Every option changes one condition of the light, of the apparatus or of the atoms, and `--help` lists them. With `--optimize` the program searches every setting of the light again for the new condition, as the study does before it compares two schemes. With a quarter of the light returned the pair ends at <!--v:ex_held-->0.041 ± 0.002<!--/v--> with the light of the study and at <!--v:ex_again-->0.021 ± 0.001<!--/v--> after the search. [Chapter 16](../chapters/16_light_powers/README.md#the-returned-light) gives <!--v:ex_quarter-->0.023 ± 0.001<!--/v--> for this case, from other atoms.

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

## One program to read from top to bottom

[`minimal.py`](../minimal.py) solves the smallest version of the problem with NumPy alone and without `core/`. An atom of three levels oscillates in a harmonic site, and 80 lines hold its master equation, the stationary state and the cooling:

```bash
.venv/bin/python minimal.py
```

![The stationary occupation against the detuning with the limit of EIT cooling, and the cooling at the optimum of chapter 1, from minimal.py and from the study](../images/minimal.png)

*__Fig. 3. EIT cooling from 80 lines.__ (a) The stationary ⟨n⟩ against the detuning of the control, with the limit of [Eq. (T.27)](../theory/cooling_rates.md#t11-cooling-condition-and-cooling-limit). The recoil of the photons keeps ⟨n⟩ above it. (b) The cooling at the optimum of [chapter 1](../chapters/01_three_level/README.md) from the start at 100/15 µK, with the model of the chapter.*

At this optimum both programs give the stationary value <!--v:ex_minimal-->8.4 × 10⁻⁵<!--/v-->.

## Second programs and published experiments

![The values of second calculations against those of the study, and the model over the measured values of eight published quantities](../images/tests.png)

*__Fig. 4. Two kinds of tests.__ (a) Every value that a second program computed, against that of the study. The band is 20 percent wide on each side. (b) The model over the measurement for eight published quantities. The blue bars hold the range of the model where the paper leaves a parameter open, for the cubic lattice its standard error, and the gray boxes the error of the measurement where it is stated.*

The second programs share no more than the measured constants with the study, or take one step in another way:

- *Wave functions* describe the whole motion of an atom in three dimensions. The study moves it across the core on a classical orbit. For EIT cooling the ratio of the two values of ⟨n⟩ is <!--v:wave_ratio-->1.05 ± 0.08<!--/v--> for both pairs of the D2 line with one EOM (chapters [14](../chapters/14_polarization/VALIDATION.md#d-the-motion-across-the-core-as-a-wave-function) and [39](../chapters/39_circular_lattice/VALIDATION.md#c-the-stretched-pair-in-two-other-programs) for EIT cooling and [36](../chapters/36_raman_cooling/README.md#tests-of-the-model) for the pulses).
- *Product states* build the atom from its nuclear and electronic spins, without the matrix elements of the study ([chapter 34](../chapters/34_cooling_channels/VALIDATION.md#c-the-shifting-tone)).
- The *density matrix* keeps every coherence that the pulses of [chapter 36](../chapters/36_raman_cooling/VALIDATION.md#b-one-atom-with-its-whole-density-matrix) leave out.
- A *two-level atom* on its orbit repeats the sweeps of [chapter 45](../chapters/45_lattice_light/VALIDATION.md).
- A master equation written *from scratch* repeats [chapter 1](../chapters/01_three_level/VALIDATION.md#independent-code-and-published-results).

The model takes the light of each experiment as the paper states it, and no parameter is adjusted. It agrees with the measured fields without a light shift, with the coherence of atoms inside a fiber and with the cooling of one ion in time. For Raman cooling inside a fiber the paper leaves the frequency of the pulses open, and the range of the model holds the measured value. In a cubic lattice the model ends above the measured ⟨n⟩, with overlapping errors.

Two values of ⟨n⟩ disagree. In a flat lattice in free space the model ends <!--v:ex_flat-->4 to 7<!--/v--> times above the measured ⟨n⟩. The experiment lowered its probe at the end, which the model leaves out, and quotes the colder part of the cloud ([chapter 37](../chapters/37_best_scheme/VALIDATION.md#e-published-eit-cooling)). One ion ended well above the model, which contains no heating by its trap ([chapter 1](../chapters/01_three_level/VALIDATION.md#independent-code-and-published-results)). EIT cooling inside a hollow-core fiber has no published measurement yet. The [measurements that test the model](MEASUREMENT.md) are therefore the next step.

## From a number to its source

[`sources.py`](../sources.py) names the file of results behind every computed number of a page, and the command that computes this file:

```bash
.venv/bin/python sources.py docs/RESULTS.md 0.0073
```

```text
eats within 10 mG (chapter 29) and a second pair of coils. It reaches  >0.0073<   [eq_d2_stretched_eom_pure]
    chapters/14_polarization/results/equal.json
        cd chapters/14_polarization && python run.py equal
        every configuration of core.optima with all its settings searched for each extinction ratio,
        and its clouds at each phase of the ellipse
```

The programs write these numbers into the pages, and a check refuses a page whose number differs from the results.

## From an equation to its function

[The model](MODEL.md) states every equation from the light to the mean over the cloud on one page, with the chapter that derives it and the function that computes it.

## The complete checks

```bash
.venv/bin/python run_checks.py
```

The checks recompute ⟨n⟩ at the stored optima, repeat the tests of `core/` and compare every page and figure with the results. They take between 20 minutes and an hour. `run_checks.py 14` runs those of one chapter. They also run on Linux and on Windows at every change of the repository. [Reproduction](REPRODUCTION.md) gives the time and the memory of a full computation of each chapter.

## What the tests leave open

The tests compare programs and published light. The atoms in the core and the light that reaches them have to be measured in the apparatus itself. [The open questions](OPEN_QUESTIONS.md#in-the-apparatus) begin with these measurements. [Limitations](LIMITATIONS.md#main-assumptions) gives the weight of each of them on ⟨n⟩, and [the approximations](LIMITATIONS.md#approximations-and-initial-temperatures) those of the model.
