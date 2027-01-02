# Changelog

The notes of each [release](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/releases) give its contents. Results that a release changes stand here with both values.

## 3.3.2

The first page gave ⟨n⟩ of the design to build now for the most favorable launch of the cooling beams into the fiber alone. It now also gives the average over all launches, and the range with an iris in front of each launch lens. No other ⟨n⟩ changes.

![The distribution of the mean axial occupation over 32 sets of conditions for the best launch, averaged over all launches, behind irises and with the first mode alone](chapters/47_launch/images/fig6_sets.png)

**Added:**

- The clock pair with one EOM in the 32 sets of conditions, averaged over all launches of the two cooling beams ([chapter 24](chapters/24_tolerances/README.md#unmeasured-properties-of-the-apparatus)). Its median is 0.11 ± 0.01, and 68 percent of the sets lie between 0.069 and 0.15. For the most favorable launch these values are 0.062 and 0.042 to 0.099.
- Tests of the two published experiments on EIT cooling whose ⟨n⟩ lies furthest from the model. For a two-dimensional lattice the paper gives the colder part of the velocities after a slow release, in a residual field of 10 mG. Read in this way the model gives 0.13 to 0.19, against 0.07 ± 0.04 measured ([chapter 37](chapters/37_best_scheme/VALIDATION.md#e-published-eit-cooling)). Version 3.3.1 stated 4 to 7 times the measured value, from the mean over the colder half and over all of the sites without a field. For one trapped ion neither a heating by the trap nor impure light in the strong beam explains the difference ([chapter 1](chapters/01_three_level/VALIDATION.md#independent-code-and-published-results)).
- The three-dimensional lattice of a third experiment in a field of 10 mG. The model then gives 0.15 ± 0.02, against 0.17 ± 0.04 measured and 0.23 ± 0.03 without a field.
- The factor of 2.1 by which the irises lower this median ([chapter 47](chapters/47_launch/README.md#statistics-over-the-likely-conditions)).
- An estimate of the atoms lost by light-assisted collisions in [limitations](docs/LIMITATIONS.md#independent-atoms), from chapter 23.

![The model of EIT cooling with the light of two published experiments, against the time, over the sites and after a slow release of the lattice](chapters/37_best_scheme/images/figv2_experiments.png)

**Fixed:**

- Eight stages of chapters 36 and 37 stopped with an error when they were computed anew, since [`core/keep.py`](core/keep.py) did not accept a function with bound arguments. The stored results are not affected.

**Changed:**

- The clock pair is a blue square and the stretched pair a vermilion circle in the figures of the first page and of the [results](docs/RESULTS.md). No marker of Figs. 4 and 5 of the first page hides another one, and Fig. 1 of [chapter 42](chapters/42_noise/README.md) gives each scheme a line of its own.
- The caption of Fig. 4 on the first page says that the ranges hold for the most favorable launch.
- The figures of the [limitations](docs/LIMITATIONS.md) are numbered from 1 to 10.

The new values are computed anew with

```bash
(cd chapters/24_tolerances && python run.py launches)
(cd chapters/37_best_scheme && python run.py released && python run.py stray)
```

## 3.3.1

One factor on the page of the limitations was wrong, and sentences of several pages contradicted a value or a paper. No ⟨n⟩ of a configuration changes.

**Added:**

- The spectroscopy and the superradiance of strontium atoms in a lattice inside a hollow-core fiber (Okaba et al. 2014 and 2019) in the [applications](docs/APPLICATIONS.md), and the heating of these atoms by a reflection in [chapter 20](chapters/20_transport/README.md#stray-reflection-of-a-lattice-beam).

**Fixed:**

- [Limitations](docs/LIMITATIONS.md#independent-atoms) gave a factor of 1.4 ± 0.1 by which the collisions in a cloud of 10⁴ atoms raise ⟨n⟩ of the design to build now in unchanged light. It is 2.1 ± 0.2, in agreement with chapter 23. Every factor of Fig. 1 there now comes from 4,400 or 8,800 atoms, and the others change within their errors.
- [Design choices](docs/DESIGN.md#cooling-scheme) listed Okaba et al. (2014) with the cooling experiments. Their paper reports spectroscopy.
- [Design choices](docs/DESIGN.md#cooling-scheme) gave the three orders of magnitude of Wang et al. (2022) for the sensitivity of their interferometer. They belong to its interrogation time.
- [Chapter 11](chapters/11_d2_line/README.md#the-frequencies-of-the-two-modulators) said that one synthesizer for both modulators removes its drift from the Raman detuning. The relative drift of the reference clock enters with 6.83 GHz.
- [Chapter 36](chapters/36_raman_cooling/README.md#tests-of-the-model) said that the model lies above the measurement. The measured 0.25 lies inside the range of the model.
- [Chapter 44](chapters/44_tripods/README.md#two-distances-from-the-axis) said that a second control has no effect on the D2 line. The search leaves it off there.
- Chapters 17, 34, 38 and 39 each had a sentence that contradicted one of their values.
- Fig. 2a of the [first experiment](docs/FIRST_EXPERIMENT.md) drew the two lowest bars slightly too long.

**Changed:**

- On the first page Fig. 1 holds the spectrum and the cooling of the design to build now, and Fig. 4 the five configurations for the laser at 780 nm. The comparison with Raman pulses names the pair of sublevels of each value, and the simulated run its conditions.
- [Results](docs/RESULTS.md) leaves out the configurations that one chapter alone concerns.
- The pages say that the 32 sets of conditions are drawn from assumed ranges ([list](chapters/24_tolerances/APPENDIX.md#c-the-apparatus)).

## 3.3.0

The clouds with light in the second guided mode average over independent phases of the lattice and of the cooling light. Chapter 24 gives the tolerance of the design to build now to the power of its returned beam.

![The mean axial occupation of both pairs against the error of eight parameters](chapters/24_tolerances/images/fig1_parameters.png)

**Fixed:**

- The averages over the phases between LP₀₁ and LP₀₂ took dependent pairs in the lattice and in the cooling light. They now take independent ones ([validation](chapters/24_tolerances/VALIDATION.md#phases-of-the-two-guided-modes)). Over the 32 sets of conditions the clock pair with one EOM has a median ⟨n⟩ of 0.062 (3.2.0: 0.063), and 68 percent of the sets lie between 0.042 and 0.099 (0.041 and 0.085). The median of the stretched pair is 0.025 (0.029). At 25 G the clock pair has 0.070 (0.063). With light of the cooling laser through AOMs the medians are 0.018 for the Raman pulses (0.016) and 0.023 for EIT cooling (0.025).
- One percent of the light in LP₀₂ raises ⟨n⟩ of the design to build now 1.5 times in unchanged light (3.2.0: 1.33).
- [Chapter 14](chapters/14_polarization/README.md#impure-light-in-a-stronger-field) named the opposite component of the control as the cause of the heating in impure light. The opposite component of the pump causes most of it near 7 G. No value of ⟨n⟩ changes.

**New:**

- [Chapter 24](chapters/24_tolerances/README.md#tuning-parameters-of-the-light) gives the tolerance to the power of the returned beam. In unchanged light 10 percent less raises ⟨n⟩ of the design to build now by a factor of 1.8 and 10 percent more by 1.3.
- [Appendix 24E](chapters/24_tolerances/APPENDIX.md#e-the-field-for-a-measured-apparatus) maps where 25 G gives a lower ⟨n⟩ of the clock pair than 4 G. With a quarter of the light returned this holds up to 3 percent in LP₀₂ at 10 dB and below 0.8 percent at 20 dB.
- The empirical formula agrees with the clouds of the clock pair within 11 percent rms on 16 new sets of conditions.
- [Chapter 19](chapters/19_guided_mode/README.md#light-optimized-for-two-modes) takes one percent of the light in LP₀₂ at the most and at the least favorable launch. The design to build now has 0.025 and 0.060, the long-term design 0.032 and 0.034.
- `simulate.py --second-mode` takes this share, and `run.py --help` prints the stages of a chapter.
- [Chapter 14](chapters/14_polarization/VALIDATION.md#f-the-axial-levels) searches the light of the D1 line with every atom of the start. In pure light the stretched pair with one EOM reaches 0.010 and the clock pair with a pump laser 0.021.

**Changed:**

- A diagonalization in independent parts halves the computing time of the clock pair.
- In chapter 24 the stage and the file `knobs` are now `parameters`.

## 3.2.0

The design to build now is one light in every chapter, figure and table that names it. An empirical formula gives the ⟨n⟩ of optimized light for a measured apparatus.

![The mean axial occupation of the formula against that of the clouds for both pairs, and the part that each source of heat adds](chapters/24_tolerances/images/fig4_law.png)

**New:**

- [Chapter 24](chapters/24_tolerances/README.md#empirical-formula-for-a-measured-apparatus) gives ⟨n⟩ of either pair in optimized light from four properties of the apparatus: the returned light, the light in LP₀₂, the partners in a site and the purity. For the clock pair the formula holds within 16 percent rms over 32 likely sets of conditions. The purity has a first-order Sobol index of 36 percent and the returned light one of 23 percent.
- The same chapter follows the light of the ideal conditions, left unchanged, in these 32 sets. The clock pair then has a median of 1.8, against 0.063 in light optimized for each set.
- [Chapter 47](chapters/47_launch/README.md#statistics-over-the-likely-conditions) puts an iris in front of every launch lens in these sets. The median falls from 0.063 to 0.051, and 68 percent of the sets lie between 0.038 and 0.067 in place of 0.041 and 0.085.
- [Limitations](docs/LIMITATIONS.md#main-assumptions) weighs eighteen assumptions for this design and for the stretched pair of the same modulator, each with one of them changed and the light held.
- [`latex/commands.tex`](latex/README.md) holds all that a page of the LaTeX version needs, so that it compiles in other documents.
- `simulate.py` and `experiment.py` refuse numbers outside the range of the model.

**Changed:**

- Section titles are technical terms, and the links to the sections change with them.

**Fixed:**

- The pages had called two lights the design to build now, that of chapter 13 with ⟨n⟩ = 0.027 and that of chapter 14 with 0.016. The name now stands for the second one alone, and the first is the design of chapter 13.
- The tables for the control system in [chapter 41](chapters/41_sequences/README.md) hold the fields of this design and of the memory, 4.39 G and 5.25 G in place of 3.23 G and 4.40 G.
- With this light chapters [24](chapters/24_tolerances/README.md) and [41](chapters/41_sequences/README.md) compute the tolerances and the tuning, and chapters [43](chapters/43_claims/README.md) and [45](chapters/45_lattice_light/README.md) the errors of the readings. With 10⁵ atoms two readings give the share of the excited atoms within 5 percent in place of 3.
- The first page names its ⟨n⟩ as the mean from 7 to 10 ms and marks the configurations that the hottest atoms warm.
- Every program uses one thread for its matrices, so that a new chapter is drawn in one minute in place of seven.

## 3.1.1

The hottest atoms of the start. The clouds keep 16 axial levels, and the atoms that start above them now have a test of their own.

![The mean axial occupation of sixteen configurations for clouds whose sites keep sixteen axial levels, and with the atoms of the levels above them](chapters/14_polarization/images/figV5_hot.png)

**Fixed:**

- The clouds leave out the 0.8 percent of the atoms that start above the axial level 15. [Chapter 14](chapters/14_polarization/VALIDATION.md#f-the-axial-levels) follows them on their own. With them the clock pair with one EOM ends at 0.0174 ± 0.0004 in pure light, where the clouds give 0.016.
- Three lights hardly cool these atoms. In pure light the stretched pair of the D1 line with one EOM goes from 0.0064 to 0.015. The clock pair of this line with the pump laser goes from 0.016 to 0.034, and the clock pair at 25 G from 0.013 to 0.018. At 10 dB the last one goes from 0.028 to 0.029. The other 17 cases of the test rise by at most 0.002, and the Raman pulses cool these atoms.
- With 1.4 partners in a site 20 clouds in place of 4 lie 13 percent above the straight line between 0 and 14 partners ([chapter 23](chapters/23_density/VALIDATION.md#the-collisions)).
- `python sources.py` names the right file for six numbers of [chapter 47](chapters/47_launch/README.md). This page also gives the span of Gaussian beams in fibers near 100 mm beside its own.

The other pages keep the values of the clouds.

## 3.1.0

The launch of the light into the fiber. A new chapter follows each cooling beam from the launch lens to the atoms, on the axis of the core and beside it.

![A beam that passes an iris and a lens into the core, the field of three beams at the end of the fiber, and the light outside the first mode against the radius of the iris](chapters/47_launch/images/fig1_iris.png)

**New:**

- [Chapter 47](chapters/47_launch/README.md): a round iris of the radius 0.61 λf/a in front of each launch lens, with a = 26.1 µm for the mode of this study, lowers the light outside LP₀₁ from 1.1 to 0.16 percent of the guided power. The clock pair on the D2 line then ends at 0.0189 ± 0.0008 on average over five sets of phases of the modes. With Gaussian beams it ends between 0.027 and 0.048.
- The same chapter follows beams beside the axis, whose light fills the mode LP₁₁. With the focus of the cooling light 1 µm from the axis the pair ends between 0.019 and 0.024, and at 2 µm between 0.024 and 0.039. The transmitted power hardly shows such an error. Two scans, of the focus across the core and of the tilt, find the axis.
- [`core/launch.py`](core/launch.py) holds the modes of displaced and tilted beams and quantum trajectories in light that depends on the angle around the axis.
- [Chapter 19](chapters/19_guided_mode/README.md#the-launch-of-the-two-cooling-beams) shows which of the returned tones the launch acts on.

![The center of the forward beam and of the returned beam along the fiber near the atoms, and the mean axial occupation against the displacement of the focus](chapters/47_launch/images/fig4_cooling.png)

**Fixed:**

- ⟨n⟩ rises with the number of atoms in a site nearly in proportion. [Chapter 23](chapters/23_density/VALIDATION.md#the-collisions) gives the difference from a straight line.
- The correction of ⟨n⟩ from the counts is uncertain by about 15 percent. In runs with one atom in a site the corrected readings are 16 ± 7 and 10 ± 5 percent too high at 20 and 10 dB. The pages had given the scatter of 6 percent among the clouds that calibrate it ([chapter 45](chapters/45_lattice_light/VALIDATION.md#e-the-sweeps-in-a-whole-run)).
- The clock pair with one percent of the light in LP₀₂ has one value on every page, 0.020.
- The cooling of the clock pair needs no magnetic shield. For the Raman pulses that read ⟨n⟩ the field has to repeat within about 30 mG.
- Cooling with a modulated lattice beam takes more drive power than a common crystal modulator is rated for ([chapter 45](chapters/45_lattice_light/README.md#cooling-with-the-same-beam)).
- The LaTeX pages set µm, µs and µK upright and keep every index.

## 3.0.3

Two corrections. A sensor of heating now follows the axial levels one by one, and the lengths of the fiber in the launch of the beams stand for sets of phases.

**Fixed:**

- [Chapter 40](chapters/40_uses/README.md#sensor-of-heating) had turned the count of atoms above the axial ground level into quanta as for thermal populations. A collision lifts an atom by several levels at once, and intensity noise lifts it by two. The populations of the levels are now followed for each kind of heating ([Eq. A40.5](chapters/40_uses/APPENDIX.md#c-the-counting-error)).
- The best cloud of 1.1 mm then holds about 2500 atoms in place of 600. In one run it resolves 0.11 quanta per second of a lattice that shakes, in place of 0.21, and 0.20 quanta per second of intensity noise. With one atom in each site 10⁴ atoms resolve intensity noise of −130 dB/Hz in place of −133.
- [Chapter 19](chapters/19_guided_mode/README.md#the-launch-of-the-two-cooling-beams) follows the Gaussian beams through five fibers of about 100 mm. [The fiber in the vacuum chamber](docs/APPARATUS.md#the-guided-mode) is longer. The page now says that each length stands for one set of phases of the modes. For ten lengths near 1 m and 1.5 m the estimate lies between 0.027 and 0.052, within the span of the short fibers.

No other value changes.

## 3.0.2

One page now holds the numbers of a first experiment. The launch of the cooling beams takes the place of a phase drawn anew for each atom, and each use of the cold cloud states its trade-off.

![The mean axial occupation of the clock pair when one condition of the apparatus changes and when several do](images/first.png)

*The clock pair of the D2 line in the apparatus, with the light optimized for each condition (filled) and in the settings of the ideal conditions (open).*

**New:**

- [The first experiment](docs/FIRST_EXPERIMENT.md) gives ⟨n⟩ for each condition of the apparatus, follows the atoms from the molasses to the counts and orders the measurements by what they decide.
- [Chapter 19](chapters/19_guided_mode/README.md#the-launch-of-the-two-cooling-beams) follows the launch of the two cooling beams. Its phases have the same sum at every atom. With one percent of every beam in LP₀₂ the clock pair with one EOM ends between 0.020 and 0.094, depending on the launch. Centered Gaussian beams bring it to between 0.024 and 0.062. The stretched pair stays at or below 0.017.
- [Chapter 24](chapters/24_tolerances/run.py) stores the clock pair with a quarter and a tenth of the light returned in impure light (stage `first`).
- [Chapter 45](chapters/45_lattice_light/VALIDATION.md#e-the-sweeps-in-a-whole-run) gives the factor that corrects ⟨n⟩ from the counts. The whole runs then read 0.043 ± 0.002 at 20 dB and 0.085 ± 0.004 at 10 dB, for 0.045 ± 0.002 and 0.086 ± 0.002.

**Changed:**

- [Applications](docs/APPLICATIONS.md) states what each use gains, takes and gives up. It no longer discusses registers of single atoms.
- The atoms of a shared site heat each other by 19 quanta per second for each partner. [Chapter 40](chapters/40_uses/README.md#sensor-of-heating) had left this out for a sensor of heating. The best cloud of 1.1 mm holds about 600 atoms and resolves 0.21 quanta per second in one run. The former value of 0.022 holds for 10⁴ atoms with one in each site.
- Chapter 40 takes the cloud in light of 20 dB, with ⟨n⟩ = 0.023 in place of 0.027.
- Wave functions in three dimensions for 39 sets of settings give 0.99 ± 0.05 times the ⟨n⟩ of classical orbits, in place of 1.02 ± 0.08 for 26 sets ([chapter 14](chapters/14_polarization/VALIDATION.md#d-the-motion-across-the-core-as-a-wave-function)).
- The errors of the simulated runs come from whole runs drawn again. They change by less than a fifth.

## 3.0.1

Searches from settings spread over the whole range found better light for the clock pairs near 25 G, for ⁸⁵Rb and for some of the 32 likely sets of conditions.

![The lowest estimate of the mean axial occupation of the clock pair against the magnetic field, and its clouds at 25 G](chapters/14_polarization/images/fig5_field.png)

*The clock pair of the D2 line in the light of one EOM against the field, with every other setting searched again at each field, and its clouds at 25 G.*

**Colder light:**

- At 25 G and with the same light sources the clock pair ends at 0.015 at 20 dB and at 0.028 at 10 dB, against 0.023 and 0.053 near 4 G ([chapter 14](chapters/14_polarization/README.md#impure-light-in-a-stronger-field)). The field may err by 0.3 G or 13°.
- Near 4 G the clock pair ends at 0.053 in place of 0.064 at 10 dB. Its median over the 32 sets falls from 0.080 to 0.063, as at 25 G.
- ⁸⁵Rb in the light of five AOMs ends at 0.017 in place of 0.023 in pure light and at 0.033 in place of 0.047 at 10 dB ([chapter 33](chapters/33_aom_light/README.md)). Its median falls from 0.063 to 0.040.
- On the D1 line the clock pair with a pump laser ends at 0.018 and 0.031 at 20 and 10 dB, in place of 0.032 and 0.099.

**Tests:**

- [Chapter 37](chapters/37_best_scheme/VALIDATION.md#f-one-atom-in-an-optical-tweezer) computes the published EIT cooling of one atom in an optical tweezer. The model ends at 0.57 ± 0.01 and 1.07 ± 0.02 for two angles of the probe, against 1.18 ± 0.05 measured and 0.002 for three levels.
- [Chapter 43](chapters/43_claims/README.md#the-motion-across-the-core) cancels the light shift of the clock pair and optimizes every other setting again. The pair ends at 0.020 in place of 0.013.
- `simulate.py --elsewhere` tests whether other settings cool better ([testing](docs/TESTING.md#test-of-the-optimum)).
- Wave functions in three dimensions for 26 configurations give 1.02 ± 0.08 times the ⟨n⟩ of classical orbits ([chapter 14](chapters/14_polarization/VALIDATION.md#d-the-motion-across-the-core-as-a-wave-function)).

![The mean axial occupation of the clock pair and of the stretched pair against the share of the light in the second guided mode, with one phase between the modes in both cooling beams and with a phase of its own in the returned light](https://raw.githubusercontent.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/v3.0.1/chapters/19_guided_mode/images/fig5_returned.png)

*Two configurations against the share of every beam in the mode LP₀₂. The returned light has the phase of the forward beam between the two modes, or one of its own.*

**New:**

- [Chapter 34](chapters/34_cooling_channels/README.md#the-rate-across-the-core) finds the light that is best for an atom at rest on the axis. On the D1 line it cools this atom to 0.0013 and leaves the moving cloud at 0.45.
- [Chapter 23](chapters/23_density/README.md#light-for-several-atoms-in-a-site) optimizes the light for clouds of 3 × 10³ to 10⁵ atoms. With 10⁵ atoms the clock pair with one EOM ends at 0.060 in place of 0.15.
- [Chapter 19](chapters/19_guided_mode/README.md#the-launch-of-the-two-cooling-beams) gives the returned light a phase of its own between LP₀₁ and LP₀₂. One percent in every beam then raises the clock pair from 0.016 to 0.057, and the radius of the beams avoids it. The 32 sets of conditions hold for one phase in both cooling beams.
- [Chapter 40](chapters/40_uses/README.md#figures-of-merit) gives figures of merit against the occupation, and names published work on Rydberg excitation in place of an estimate.

**Fixed:**

- `python run.py` without a stage stopped in chapters 34 and 46.
- The published Raman cooling in a fiber states the frequency of its pulses. [Chapter 36](chapters/36_raman_cooling/README.md#tests-of-the-model) said that it does not.

## 3.0.0

Cesium joins the two isotopes of rubidium, and one command now follows the same atoms through a whole run of the experiment.

![⟨n⟩ of the best pairs of cesium and of rubidium on both lines, for three initial temperatures, impure light, a field that scatters and several atoms in a site](chapters/46_cesium/images/fig3_clouds.png)

*⟨n⟩ of the best pairs of ¹³³Cs, ⁸⁷Rb and ⁸⁵Rb under each condition.*

[Chapter 46](chapters/46_cesium/README.md) puts ¹³³Cs into the same lattice and cools it with free tones at 895 and 852 nm, with every setting optimized as for rubidium. In pure light the stretched pair of cesium ends at 0.0029 on the D1 line and at 0.0042 on the D2 line, against 0.0044 and 0.0058 for ⁸⁷Rb. The lattice shifts the lines of cesium less, so that the narrow resonance stays closer to the red sideband across the core. No pump fills the clock pair of cesium, and its other pairs take a field that repeats within about 10 mG. The polarizabilities, the collisions and the lines of cesium stand in `core/`, and `ISOTOPE = 133` in `config.py` selects them. The polarizabilities give two published wavelengths.

[`experiment.py`](experiment.py) loads atoms from the molasses into the moving lattice, cools them in the core, collects them in one sublevel and counts them with sweeps on both sidebands. A quarter of the light returns, and the atoms collide and are heated by the lattice. In light of 20 dB they end at ⟨n⟩ = 0.045 ± 0.002, and the counts give 0.039 ± 0.002, since the hotter atoms are counted in part only ([testing](docs/TESTING.md#simulation-of-the-experiment)).

![The mean axial occupation of the simulated atoms during the cooling, the atoms counted after each sweep, and the mean axial occupation from the counts against that of the atoms](images/experiment.png)

*The simulated runs of experiment.py for three extinction ratios.*

The [guide to the shared code](core/README.md) now names every module.

## 2.10.1

**Correction.** The power of a tone on the D2 line was too low by a factor of two wherever `core/aom.py` gave it. It took the dipole of the whole line in place of that of its strongest transition. A test now compares it with the saturation intensity of the line. No occupation changes, since the model works with Rabi frequencies.

- The further tone of [chapter 43](chapters/43_claims/README.md#the-motion-across-the-core) takes 2.2 and 4.4 µW below the control and 1.7 µW above it, in place of 1.1, 2.2 and 0.8 µW.
- The control of the AOM light needs up to 0.20 µW in place of 0.098 µW, and the larger of the two weak tones 1.3 nW in place of 0.64 nW. Every tone keeps a reserve of a factor of 1000 or more, in place of 3000 ([chapter 33](chapters/33_aom_light/README.md)). The drives in the table of its [appendix](chapters/33_aom_light/APPENDIX.md#b-the-drives) follow the present settings of the light.
- The pump of the clock pair brings 7.5 × 10⁶ photons into the fiber in 10 ms and that of the stretched pair 1.1 × 10⁶. A cloud of 10⁴ atoms absorbs at most 4 and 12 percent of them, in place of 8 and 24 percent ([chapter 32](chapters/32_free_tones/README.md)).
- `simulate.py --tones` prints the corrected powers as well.

## 2.10.0

An experiment can test the central result of the study with one more weak tone ([chapter 43](chapters/43_claims/README.md#the-motion-across-the-core)). EIT cooling reaches the moving cloud when its narrow resonance stays on the red sideband of the atoms across the core. This takes a light shift of the two sublevels of the pair against each other, which the level F′ = 3 supplies in the design to build now. A tone of 1 to 2 µW, 3 GHz from the control, changes this shift. At 20 dB ⟨n⟩ of the moving cloud then rises from 0.021 to 0.042 and 0.086. An atom at rest stays between 0.018 and 0.024, since the frequency of the probe follows the shift.

![The narrow resonance of the clock pair and the red sideband across the core for three light shifts of the pair, and the mean occupation against this shift](chapters/43_claims/images/fig5_tone.png)

*The narrow resonance across the core, and ⟨n⟩ of the moving cloud and of an atom at rest against the light shift of the pair.*

**Correction.** The comparison of both methods over the 32 likely apparatus joined two statistics that do not belong together ([chapter 37](chapters/37_best_scheme/README.md#the-same-conditions-for-both-methods)). The medians of 0.016 and 0.025 are those of the pulses on |1,−1⟩ and of the stretched pair, and the pulses end lower in 27 of the 32. The factor of 1.9 compares the better scheme of each method in each apparatus.

In the elliptical light of the lattice the stretched pair ends at 0.0053 for one sense of the ellipse and at 0.011 for the other at 20 dB, in the estimate of the search. The former values of 0.0051 and 0.0065 belong to pure light ([chapter 45](chapters/45_lattice_light/README.md)).

The first page counts the atoms in the axial ground level among those on bound orbits at the start. It also gives the reason to begin with the clock pair, whose field of 4.4 G may err by a gauss.

## 2.9.0

EIT cooling and Raman pulses now cool the same clouds in the same apparatus, with every setting of both optimized for each condition ([chapter 37](chapters/37_best_scheme/README.md#the-same-conditions-for-both-methods)). When both take their light from the 780 nm laser through acousto-optic modulators (AOMs), the pulses end at 0.0024 and EIT cooling at 0.0058 for one ⁸⁷Rb atom in pure light. At 10 dB both end near 0.0086. The medians over the likely apparatus are 0.016 and 0.025, and in the same apparatus the pulses lead by a median factor of 1.9.

![The lowest mean axial occupation of EIT cooling and of the Raman pulses in the same conditions, for three sources of light](chapters/37_best_scheme/images/fig1_against.png)

*⟨n⟩ of both methods in the same conditions of the apparatus, each at its own optimum.*

The first page orders the configurations by the electro-optic modulators (EOMs) of their cooling light, each with and without a magnetic shield. It counts the EOM of the pulses that read ⟨n⟩ as well.

An EOM for each beam makes the independent tones of ⁸⁷Rb ([chapter 33](chapters/33_aom_light/README.md#electro-optic-modulator-in-each-beam)). In fields of 23 to 29 G the clock pair then ends at 0.011 in place of 0.016, and at 10 dB at 0.023 in place of 0.064.

The AOM of the design to build now has its best drive at 134 MHz in place of 99 MHz. ⟨n⟩ falls from 0.024 to 0.016 in pure light and from 0.12 to 0.064 at 10 dB ([chapter 24](chapters/24_tolerances/README.md#the-aom-of-the-returned-beam)).

**Correction.** Degenerate Raman pulses do not cool these clouds, and their value of 0.0086 is gone from chapters 36 and 37. Two beams of one frequency also make a static light shift along the field, which the calculation had left out. A pulse then moves 1 percent of the atoms, against 45 without it ([chapter 36](chapters/36_raman_cooling/README.md#degenerate-raman-cooling)).

The values of [chapter 14](chapters/14_polarization/README.md#optimized-light-at-each-purity) come from further clouds that took no part in the choice of the settings. They are 1.01 ± 0.01 times the earlier ones on average.

The stretched pair has a second optimum near 36 G, the lower one in 18 of the 32 likely apparatus. Its median goes from 0.031 to 0.032.

The reading with the light of the lattice takes no second beam ([chapter 45](chapters/45_lattice_light/README.md#position-of-the-modulator)). The modulator stands in one lattice beam, whose light a fixed wave plate makes slightly elliptical. It drives the sidebands and no carrier.

The motion of the atoms was tested as a wave function in three dimensions for two configurations ([chapter 14](chapters/14_polarization/VALIDATION.md#d-the-motion-across-the-core-as-a-wave-function)). Such clouds end at 1.05 ± 0.08 times the value of the classical orbits.

## 2.8.0

Every comparison of the study now shows light that is optimized for the case at hand, within what an EOM or AOMs allow. Three figures had held the light of another case.

![The mean axial occupation of the configurations on the D2 line with one condition of the apparatus changed at a time, with the light optimized for each condition](images/conditions.png)

*⟨n⟩ on the D2 line with one condition of the apparatus changed at a time.*

[Chapter 24](chapters/24_tolerances/README.md#unmeasured-properties-of-the-apparatus) searches the light again for each of 32 likely apparatus. With one EOM the median ⟨n⟩ of the clock pair is 0.078 in place of 0.17, and that of the stretched pair 0.031 in place of 0.048. The returned light accounts for about half of the spread of the clock pair.

[Chapter 33](chapters/33_aom_light/README.md#both-isotopes-from-the-same-vapor) compares ⁸⁵Rb and ⁸⁷Rb from the same vapor, which gives 2.6 times more ⁸⁵Rb, in the light of an AOM for each tone. With one atom in a site the stretched pair of ⁸⁵Rb ends at 0.0083 in place of 0.012 on the D1 line and at 0.023 in place of 0.027 on the D2 line, after the same search as for ⁸⁷Rb. In the clouds from the same vapor the two isotopes end equally cold on the D1 line. The collisions of ⁸⁵Rb are now computed.

The stretched pair on the D2 line takes the weak line that empties |1,0⟩ as a fifth tone of the AOMs. It ends at 0.0073 in place of 0.0097 at 20 dB and at 0.0093 in place of 0.0097 at 10 dB ([chapter 14](chapters/14_polarization/README.md#optimized-light-at-each-purity)).

Chapters 32, 34 and 37 take their values from the same searches, so that each case has one value on every page.

The first page quotes the design to build now with its light optimized, which reaches 0.024 in pure light and 0.038 at 20 dB. The settings of chapter 13 reach 0.027. With the AOM of the returned beam at 134 MHz in place of 99 MHz the two optimized values are 0.016 and 0.023. Over the 32 apparatus the best frequency of this AOM lies between 122 and 133 MHz.

The estimate of ⟨n⟩ for a tilted field takes half of its former time, with the same result.

## 2.7.1

`sources.py` finds the file of results behind 3,176 of the 3,731 computed numbers, against 3,097 before. The test changes a file by one percent and compares twelve digits of every number. The numbers without a file follow from [`config.py`](config.py) and the modules of [`core/`](core/README.md). No result changes.

## 2.7.0

The repository has a shorter first page, a page that tests the simulation, a guide to its extension and the whole text as LaTeX.

![The values of second calculations against those of the study, and the model over the measured values of eight published quantities](images/tests.png)

*Every value that a second program computed against that of the study, and the model over eight published measurements.*

`simulate.py` cools a cloud for one configuration under conditions of choice within a minute or two and sets ⟨n⟩ beside the value of the study. `minimal.py` solves the three-level atom of chapter 1 with NumPy alone and gives the same stationary value, 8.4 × 10⁻⁵. `sources.py` names the file and the command behind every computed number of a page. [Testing the simulation](docs/TESTING.md) explains the three programs. It gathers the second calculations and the published experiments. [The model](docs/MODEL.md) states every equation on one page, with its chapter and its function.

The folder [`latex/`](latex/README.md) holds the theory, the chapters with their derivations and the pages of `docs/` as LaTeX, with vector figures and one list of references.

The chapters keep their folders and are grouped by eight themes on [their map](chapters/README.md). [Open questions](docs/OPEN_QUESTIONS.md) replaces the pages of the planned chapters. [The measurement](docs/MEASUREMENT.md) now holds the page on thermometry, [the limitations](docs/LIMITATIONS.md) that on the approximations and the map of the chapters that on their optima.

Chapter 44 adds estimates of the clock pair of the D1 line with two further tones at once. The searches combine a second probe, a second and a third control and the tone that shifts the two sublevels. This tone alone stays the best addition. Chapter 45 adds the modulator of the second beam. Its index sets the share of the carrier, and a modulator in a lattice beam drives the sidebands only when the two beams of the lattice differ in the phase of their sidebands.

## 2.6.0

Chapter 45 takes the Raman pulses of the measurement from the light of the lattice. A second beam at 1064 nm, with one line 6.8 GHz from the lattice and polarized across it, joins the two hyperfine levels. One slow sweep over the red sidebands counts the atoms above the axial ground level. The chapter gives the power, the errors of the frequency and the number of atoms that the reading needs, and the cooling by the same sweeps. A microwave can take the place of the beam when the linear polarizations of the two lattice beams differ.

![The share of the atoms of each axial level that one sweep moves against the power of the second beam, and that of n = 1 against an error of its frequency](chapters/45_lattice_light/images/fig2_sweeps.png)

*The atoms that one sweep of the lattice light moves to the other hyperfine level.*

Chapter 44 adds a second control to the clock pair. The tripod has two dark points and two narrow resonances. An atom at rest gains nothing from it. In the moving cloud of the D1 line the two resonances meet the red sideband at two distances from the axis, and ⟨n⟩ falls from 0.014 to 0.0099. The second control needs the field within 40 mG, a second probe within 10 mG.

Chapter 34 takes the settings of this case from chapter 44. ⟨n⟩ of the clock pair with two controls on the D1 line changes from 0.015 to 0.0099 there.

## 2.5.0

Chapter 43 leads from the counts to the claims. A second measurement reads the axial levels from the velocities of the atoms after the lattice is lowered. A known step of the lattice calibrates it in the experiment. The chapter compares five estimators in 64 apparatus with unknown properties and gives the order of the runs against drifts. For each claim it states the number of atoms that it needs.

![The reading of five estimators over the true value in 64 simulated apparatus](chapters/43_claims/images/fig3_estimators.png)

*The bias and the spread of five estimators in 64 simulated apparatus, for the clock pair and the stretched pair.*

## 2.4.0

Chapter 42 compares ten kinds of noise by the amplitude that raises ⟨n⟩ by half, and computes the techniques against them. A trigger at the best phase of the mains doubles the field at 50 Hz that the stretched pair bears. A coil that cancels nine tenths of it keeps ⟨n⟩ at 0.0047 in 100 mG. One laser for both lattice beams, over paths equal within 1.2 m, keeps their relative phase below the noise that warms the atoms.

![The amplitude of ten kinds of noise that each scheme tolerates, over that of the most sensitive scheme](chapters/42_noise/images/fig1_tolerances.png)

*The amplitude of ten kinds of noise at which ⟨n⟩ rises by half, for four schemes, over that of the most sensitive one.*

## 2.3.0

Chapter 41 puts the parts of the experiment into the order of a run, from the trap above the fiber to the last count. A run takes 56 ms after the loading of the trap. The clock pair needs no wait for the field, and the stretched pair waits for seven time constants of the coils. Simulated laboratories with errors in every parameter find their settings within ten runs of 10⁴ atoms.

A second laser 500 GHz below the D2 line gives the Raman pulses, with an EOM in one of its two beams. Two linear polarizations at right angles drive the pulses without a light shift. With the light of the lattice in its place a train takes eight times longer. The same pulses cool the cloud to 0.0035 at 20 dB and to 0.0048 at 10 dB.

[tools/sequence.py](tools/sequence.py) writes and checks the table of each sequence for a control system.

## 2.2.2

Chapter 20 adds a motion of the lattice that is smooth over the whole way, along one polynomial of fifth order. Without a stray reflection it leaves the atoms as cold as the other motions. With a reflected power of 10⁻⁴ it brings 96 percent of them into the core at the mean axial occupation 3.9. A lattice that takes the same 24 ms, but stops within 0.2 ms, brings 98 percent at 1.0.

The tests of chapters 1 and 6 to 9 now take the light shift between the two ground levels that version 2.2.0 introduced. With it the independent program of `core/published.py` gives ⟨n⟩ of chapter 6 within 2 × 10⁻⁵ of the model.

## 2.2.1

Chapter 20 adds a stray reflection of one lattice beam to the transport. Version 2.2.0 stated that the lattice may move at any speed. This holds for two perfect beams alone.

With a reflected power of 10⁻⁴ a lattice at 5.3 cm/s brings 54 percent of the captured atoms into the core, at the mean axial occupation 7.8. A smooth start, 0.7 m/s and a stop within 0.2 ms bring 98 percent, at 1.0.

![The frequency difference of the lattice beams for the motions, and what arrives in the core against the reflected power](chapters/20_transport/images/fig3_stray.png)

*Motions of the lattice with a stray reflection of one beam. [Chapter 20](chapters/20_transport/README.md#stray-reflection-of-a-lattice-beam) describes the figure.*

Chapter 34 no longer sets the D2 line against an atom without the level F′ = 3, in which the light had been held. The D1 line with and without the shifting tone makes the same point with a real atom and every setting optimized (0.0049 against 0.015).

## 2.2.0

Chapter 34 gives the light shift of a pair with which the narrow resonance follows the red sideband across the core (Eq. 34.2). The D1 line lacks this shift, and two changes supply it.

- A further tone far from resonance brings the clock pair of this line to 0.0049, against 0.015 without the tone.
- Circular lattice light moves the two sublevels of the stretched pair apart. This pair ends at 0.0034 in the light of one laser with an EOM, against 0.0065 in linear light, and at 0.0026 with an AOM for each tone (chapter 39).

At 5.25 G circular light also removes the light shift that limits a memory. In a uniform field a stored pulse then returns 90 percent of what comes back at once for 87 ms, against 0.41 ms in linear light. None of the cooling schemes needs a magnetic shield.

A wider search corrects chapter 28. In a lattice of 2 W per beam the clock pair of the D2 line ends at 0.015 with its light and field optimized, against 0.031 in 2.1.1. A field of 11 G there undoes the mixing of the excited sublevels by the lattice. In circular light the pair ends at 0.0083 there.

![The clock pair of the D2 line in linear and in circular lattice light, in the lattice of the study and against its power](chapters/39_circular_lattice/images/fig4_cooling.png)

*The clock pair of the D2 line in linear and in circular lattice light, (a) in the lattice of the study and (b) against its power.*

The light shift between the two hyperfine levels of the ground state now includes the hyperfine structure of 5P and the change of the dipole elements. It is 820 Hz in this lattice (670 before).

With all errors at once these lights have the lowest medians of EIT cooling (0.0069 and 0.0047, chapter 37).

Chapter 40 computes six uses of the cooled cloud. [Applications](docs/APPLICATIONS.md) and [implementations](docs/IMPLEMENTATIONS.md) are written anew, and the first page begins with the apparatus.

Chapter 14 finds better settings for both pairs of the D1 line with an AOM for each tone. At 20, 15 and 10 dB the stretched pair ends at 0.0091, 0.011 and 0.015 (0.011, 0.013 and 0.020 before). At 20 and 15 dB the clock pair ends at 0.015 and 0.018 (0.017 and 0.023 before).

Chapter 19 now optimizes the light for two guided modes. With one percent in LP₀₂ the clock pair with one EOM ends at 0.022, against 0.016 without.

A smaller core gives no more optical depth, against the statement of 2.0.0. With the molasses 7 mm above the tip the mode of 19 µm is at the maximum ([implementations](docs/IMPLEMENTATIONS.md#the-fiber)).

## 2.1.1

Every configuration of EIT cooling now has all its settings optimized for each case. Chapter 14 does this for four extinction ratios and for clouds of 10⁴ and 10⁵ atoms, chapter 16 for the returned light, and chapter 28 for the depth and the wavelength of the lattice. Results at held settings stand beside them and are named as such.

On the D2 line the clock pair with one EOM ends at 0.016 in pure light (0.018 before), and at 0.023, 0.034 and 0.062 at 20, 15 and 10 dB (0.025, 0.036 and 0.063 before). With the same light the clock pair of the D1 line ends at 0.021. Version 2.1.0 put the D1 line ahead, with 0.022 against 0.027, since the settings of the D2 line had been searched less.

With optimized light a deeper lattice cools as well or better, except for the clock pair of the D2 line with an EOM and for the Raman pulses on |1,−1⟩ (chapter 28). In the deepest one at 1064 nm, 2 W per beam, the clock pair and the stretched pair of the D2 line end at 0.031 and 0.0051. Version 2.1.0 gave 0.20 and 0.062 there, after a shorter search.

![The mean axial occupation of the schemes against the depth and the wavelength of the lattice, with the light optimized in each lattice and with the light held](images/depth.png)

*The schemes in lattices of other depths and wavelengths, with the light optimized in each lattice (thick) and held as at 0.54 mK (thin). [The results](docs/RESULTS.md#the-lattice-and-the-number-of-atoms) describe the figure.*

Chapter 34 corrects the reason for the wide range of the D2 line. Two thirds of the light shift through F′ = 3 come from the F = 2 repumper, and one third from the control. The narrow resonance, now taken from the computed spectrum, stays within two thirds of its width of the red sideband on the D2 line.

The Raman pulses are now read at the end of every cycle between 7 and 10 ms, as EIT cooling is. Those on |1,0⟩ end at 0.0025 (0.0032 before), and degenerate Raman cooling at 0.0086 (0.0081 before). The simulated run of the published cooling ends with a whole cycle, and its sidebands read 0.18 to 0.46 (0.12 to 0.39 before). Eq. (A36.1) had the wrong sign of the detuning, while the program had the right one.

In the light of one EOM the probe of the D1 line serves 12 times more atoms than that of the D2 line (6 before, for two kinds of light, chapter 26). With every setting optimized in both modes of the lattice, the clock pair of the D2 line ends at 0.014 in the lobe of LP₀₂ and at 0.017 in LP₀₁ (chapter 25).

The standard errors of the clouds in impure light were too small, by 16 percent on average (chapters 14, 17, 25, 32, 34 and 37). The means stay.

## 2.1.0

Chapter 38 lets the light change during the cooling. With an AOM for each tone a program of the light lowers ⟨n⟩ of the stretched pair from 0.0066 to 0.0040 and that of the clock pair from 0.012 to 0.0093. The chapter also finds constant light for the design to build now that cools further, with the AOM near 120 MHz in place of 99 MHz. Chapter 17 searches the clock pair in impure light from these settings, and the stretched pair in fields from 20 to 50 G. Chapter 24 compares both pairs in the same apparatus with light of 10 to 35 dB.

The fast estimate of the clouds has a better rule for the return to the dark state ([chapter 32](chapters/32_free_tones/APPENDIX.md#a-the-estimate)). The median ratio of the clouds to it is now 1.19 (1.37 before). It moves the medians of chapter 37 over laboratories with errors.

| ⟨n⟩ on the D2 line | 2.0.0 | 2.1.0 |
|---|---|---|
| clock pair with the EOM, pure light, settings searched | 0.028 | 0.018 |
| the same at 20 dB | 0.042 | 0.025 |
| the same at 15 dB | 0.066 | 0.036 |
| the same at 10 dB | 0.13 | 0.063 |
| clock pair with free tones, median with errors of 5 percent and 10 mG | 0.014 | 0.016 |
| stretched pair with free tones, median with the same errors | 0.0071 | 0.0081 |

## 2.0.0

Chapter 36 cools the same clouds with Raman pulses. Its model is tested on the spectra of a published experiment, on the whole density matrix of one atom and on wave functions in three dimensions. Chapter 37 compares EIT cooling and Raman pulses with settings of their own under 45 conditions, in laboratories with errors, with several atoms in a site and beside published experiments. The first page now opens with these results. The results of every EIT configuration stand in [docs/RESULTS.md](docs/RESULTS.md). Second searches in chapters 17 and 32 lower ⟨n⟩ in impure light. The stretched pair of the D2 line now stays near 0.01 at an extinction ratio of 10 dB, with the EOM and with free tones.

| ⟨n⟩ with free tones ([chapter 32](chapters/32_free_tones/README.md)) | 1.18.0 | 2.0.0 |
|---|---|---|
| ⁸⁷Rb, D1 line, clock pair, 400/60 µK | 0.019 | 0.016 |
| ⁸⁷Rb, D1 line, clock pair, 20 dB | 0.019 | 0.018 |
| ⁸⁷Rb, D1 line, clock pair, 10 dB | 0.071 | 0.028 |
| ⁸⁷Rb, D1 line, stretched pair, 400/60 µK | 0.012 | 0.0087 |
| ⁸⁷Rb, D1 line, stretched pair, 10 dB | 0.024 | 0.022 |
| ⁸⁷Rb, D2 line, clock pair, 100/15 µK | 0.010 | 0.0084 |
| ⁸⁷Rb, D2 line, clock pair, 400/60 µK | 0.015 | 0.014 |
| ⁸⁷Rb, D2 line, clock pair, 10 dB | 0.033 | 0.025 |
| ⁸⁷Rb, D2 line, stretched pair, 100/15 µK | 0.0043 | 0.0039 |
| ⁸⁷Rb, D2 line, stretched pair, 400/60 µK | 0.0063 | 0.0070 |
| ⁸⁷Rb, D2 line, stretched pair, 20 dB | 0.012 | 0.011 |
| ⁸⁷Rb, D2 line, stretched pair, 10 dB | 0.045 | 0.010 |
| ⁸⁷Rb, D2 line, stretched pair, 10 mG | 0.0081 | 0.0070 |
| ⁸⁷Rb, D2 line, stretched pair, 20 mG | 0.015 | 0.012 |
| ⁸⁵Rb, D1 line, stretched pair, 20 dB | 0.012 | 0.011 |
| ⁸⁵Rb, D2 line, stretched pair, 20 dB | 0.068 | 0.052 |

## 1.18.0

Chapter 35 repeats the Raman pulses until every atom above the axial ground level is counted, at every distance from the axis alike. With 10⁵ atoms the train states ⟨n⟩ of the design to build now within 6 percent, against 15 percent for the ratio of the sidebands. The page also gives the Raman beams for cooling light that returns through the fiber.

## 1.17.0

Chapter 32 gives every tone of the cooling light its own frequency and power. The clock pair of the D2 line then ends at ⟨n⟩ = 0.012 (0.027 in the light of the EOM), and the stretched pair at 0.0057 (0.011). Chapter 33 makes this light from one laser with five AOMs. On the D1 line a second probe takes the clock pair from ⟨n⟩ = 0.014 to 0.0074 (chapter 34).

## 1.16.2

From the atoms carried into the core the design to build now has ⟨n⟩ = 0.027 (0.038 before, chapter 20). At the optical depth 100 it is 0.027 for the first atoms and 0.031 for the last ones (0.035 and 0.037 before, chapter 26).

## 1.2.0 to 1.16.1

Chapters 15 to 31 change the light, the start and the density of the clouds and read them with a Raman pulse.

Since 1.14.0 the clouds of the D2 line add the amplitudes of a scattered photon through the excited hyperfine levels, where they added the rates ([chapter 13](chapters/13_second_drive/README.md#interference-of-the-scattering-paths)). ⟨n⟩ of the design to build now changed from (3.87 ± 0.13) × 10⁻² to (2.69 ± 0.13) × 10⁻², and near zero field from (6.02 ± 0.12) × 10⁻² to (4.70 ± 0.11) × 10⁻².

## 1.1.0

Chapter 11 searches the cloud of the D2 line near zero field again, with the whole tensor light shift. Its ⟨n⟩ changes from (7.45 ± 0.13) × 10⁻² to (6.02 ± 0.12) × 10⁻².

## 0.1.0 to 1.0.0

Chapters 1 to 7 take one atom on the fiber axis, chapters 8 to 10 the cloud and chapters 11 to 13 the D2 line with a pump. Since 0.3.0 the clouds hold the bound atoms whose orbits stay inside the cut.

- Chapter 10: ⟨n⟩ changed in 0.3.0 from (1.45 ± 0.03) × 10⁻² to (1.82 ± 0.03) × 10⁻², and in 0.5.2 to (1.75 ± 0.04) × 10⁻².
- Results of chapters 9 and 10 before 0.2.2 depended on arbitrary signs of the bound-state eigenvectors.
