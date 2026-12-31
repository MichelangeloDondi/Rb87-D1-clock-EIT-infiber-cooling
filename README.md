# A design for EIT cooling of ⁸⁷Rb to the axial ground state in a hollow-core fiber

[![tests](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/actions/workflows/tests.yml/badge.svg)](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/actions/workflows/tests.yml) [![release](https://img.shields.io/github/v/release/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling)](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/releases) ![Python 3.12](https://img.shields.io/badge/python-3.12-blue) [![license: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

Atoms in the hollow core of a fiber meet guided light over centimeters. An optical lattice can hold them there. Their motion along the fiber then limits atom interferometers and experiments with motional states.

The atoms are expected to warm up on their way into the core. The light that cools them has to come along the fiber, and its intensity falls from the axis toward the wall. An atom moves across this profile within a fraction of a millisecond, so that its light shifts change continuously. Raman sideband cooling has brought ⁸⁵Rb in such a fiber to a mean axial occupation of 0.25 ([Leong et al. 2020](https://doi.org/10.1038/s41467-020-19030-2)). To my knowledge this is the lowest value measured there, and cooling by electromagnetically induced transparency (EIT) has not been demonstrated in a hollow-core fiber.

This study is a simulation and a design for the experiment. Its model holds every sublevel of the D1 and D2 lines and follows the atoms of a cloud across the core. In the light of one laser at 780 nm the atoms reach a calculated occupation of <!--v:fair_ideal_cn-->0.016<!--/v--> within 10 ms in ideal conditions. The light shifts of a neighboring level keep the cooling on resonance across the core. The purity of the light and its launch into the fiber have the largest effects on ⟨n⟩ in an experiment.

I designed and built a 1064 nm optical conveyor belt to transport ⁸⁷Rb atoms into a hollow-core fiber. We have trapped atoms above the fiber tip and are testing transport into the core.

![EIT cooling of ⁸⁷Rb atoms in the fiber lattice](images/concept.png)

*__Fig. 1. EIT cooling along the fiber axis.__ (a) The control (+z, σ⁻) and the probe (−z, σ⁺) run along the fiber and the magnetic field B. The atoms are in the sites of the lattice, at different distances r from the axis. (b) The computed excitation of the probe on the D1 line for one atom on the axis. The transition n = 1 → 0 samples it at +<!--v:concept_sideband-->299<!--/v--> kHz and cools. Its reverse heats and is <!--v:concept_ratio-->834<!--/v--> times weaker ([chapter <!--v:concept_chapter-->7<!--/v-->](chapters/07_f1_interference/README.md#the-two-paths-of-each-λ-system)). (c) The mean axial occupation ⟨n⟩ of the moving cloud against time for three designs.*

<p align="center">
<a href="docs/RESULTS.md"><img src="images/card_results.png" width="24%" alt="Results: every scheme and every condition"></a>
<a href="docs/TESTING.md"><img src="images/card_testing.png" width="24%" alt="Tests: one command, one minute"></a>
<a href="START_HERE.md"><img src="images/card_start.png" width="24%" alt="Run and extend: a guide and the open questions"></a>
<a href="latex/README.md"><img src="images/card_latex.png" width="24%" alt="Text and figures: LaTeX, PDF and vector figures"></a>
</p>

## The apparatus

The light at 780 nm comes from the all-fiber laser system that I co-developed ([Marchesini et al. 2024](https://doi.org/10.1364/OPTCON.525738)). I designed and built the optics of the conveyor belt, which bring the lattice to both ends of the fiber, and designed those that will bring the cooling light. I have operated this apparatus and built the microscope that images the fiber face, with which I align the light into the core.

![The path of the cooling light and the loading of the atoms](images/setup.png)

*__Fig. 2. Generation of the cooling light and loading of the atoms.__ (a) The optics I designed for the D2 line. The width of each line follows the logarithm of its power, for 70 percent coupled at each entry into the hollow core and 85 percent diffracted at each pass of the AOM ([details](docs/MODULATORS.md#the-path-of-the-cooling-light)). (b) The molasses and the lattice beams above the fiber tip, to scale ([details](docs/APPARATUS.md#optical-lattice-and-atom-loading)). (c) The computed spectrum of the light at the atoms, over an assumed detector noise. (d) The fiber face.*

<img src="images/apparatus/atoms_in_lattice_40ms.png" alt="⁸⁷Rb atoms trapped in the 1064 nm lattice above the fiber tip" width="480">

*__Fig. 3. ⁸⁷Rb atoms trapped in the 1064 nm lattice above the fiber tip,__ 40 ms after their loading, with the background subtracted. One camera pixel spans about 11 µm at the atoms ([drawing](tools/lattice_image.py)). Image from this apparatus, courtesy of L. Razzai and F. Nasoni.*

In a 50 cm test fiber outside vacuum 96 percent of the light sent to the fiber came out of it, after I had optimized the coupling. [The apparatus](docs/APPARATUS.md) describes the trap, the fiber and the guided light with photographs.

## Cooling with one laser

The design to build now is made for the clock pair |1,−1⟩, |2,+1⟩. It takes the 780 nm laser of the laboratory, one electro-optic modulator (EOM) and an acousto-optic modulator (AOM) driven at <!--v:fair_drive_cn-->134<!--/v--> MHz. In ideal conditions the atoms still trapped have a calculated **⟨n⟩ = <!--v:fair_ideal_cn-->0.016<!--/v-->**, the mean from 7 to 10 ms of cooling. With the hottest <!--v:hot_share-->0.8<!--/v--> percent of the atoms, which the clouds leave out, ⟨n⟩ is <!--v:hot_clock_two-->0.017<!--/v--> ([chapter 14](chapters/14_polarization/VALIDATION.md#f-the-axial-levels)).

The light inside the fiber, the noise of the field and the atoms in the core are not measured yet. Over 32 likely sets of conditions with the best launch and light optimized for each ⟨n⟩ lies between <!--v:fair_from_cn-->0.042<!--/v--> and <!--v:fair_to_cn-->0.099<!--/v--> in 68 percent of them. An iris in front of each launch lens narrows this range to <!--v:launch_sets_from-->0.038<!--/v--> to <!--v:launch_sets_to-->0.067<!--/v--> ([chapter 47](chapters/47_launch/README.md#statistics-over-the-likely-conditions)). Light left at the settings of the ideal conditions gives a median of <!--v:left_median-->1.6<!--/v--> over these sets, so that it has to be optimized for the measured apparatus ([chapter 24](chapters/24_tolerances/README.md#unmeasured-properties-of-the-apparatus)).

The level F′ = 3 lies close to this light. Its light shifts keep the resonance that cools on the red sideband from the axis to 14 µm, where most atoms are ([chapter 34](chapters/34_cooling_channels/README.md#the-rate-across-the-core)). The field of <!--v:fair_field_cn-->4.4<!--/v--> G may deviate by one gauss, so that the cooling needs no magnetic shield. The power of the returned beam has to stay constant within about 5 percent ([chapter 24](chapters/24_tolerances/README.md#tuning-parameters-of-the-light)). The Raman pulses that measure ⟨n⟩ require a second EOM, in one lattice beam, and a field that repeats within about 30 mG ([chapter 45](chapters/45_lattice_light/README.md)). At an extinction ratio of 10 dB a field of 25 G lowers ⟨n⟩ to <!--v:fair_dB10_ch-->0.028<!--/v--> with the same light sources, compared with <!--v:fair_dB10_cn-->0.053<!--/v--> near 4 G ([chapter 14](chapters/14_polarization/README.md#impure-light-in-a-stronger-field)). This holds up to 3 percent of the light in the next guided mode, and at 20 dB below <!--v:same_20-->0.8<!--/v--> percent ([chapter 24](chapters/24_tolerances/APPENDIX.md#e-the-field-for-a-measured-apparatus)).

![The mean axial occupation of the configurations with one EOM, with two and with AOMs alone, for one and for several atoms in a site, and what each configuration takes](images/results.png)

*__Fig. 4. Configurations of EIT cooling.__ Each row has its pair of ground sublevels |F,m_F⟩, and every setting is optimized for each case. (a) The calculated ⟨n⟩ of the moving cloud with one atom in a site. The open symbols are clouds that start in every axial level, in the light optimized for them, and have a higher ⟨n⟩. The bars hold 68 percent of 32 likely sets of conditions and their median, in a field that repeats (upper bar) or varies by 10 mG from run to run (lower bar). (b) The same in pure light with several atoms in a site. (c) Devices and field of each configuration, with the EOM of the measurement included. An error of the field of the given size raises ⟨n⟩ by half.*

The same laser and EOM cool the stretched pair |1,+1⟩, |2,+1⟩ to a lower value, in a field of 50 G that has to repeat within 10 mG. An EOM for each beam of the cooling light makes every tone independent. AOMs alone make the same tones, also for ⁸⁵Rb, of which the same vapor holds 2.6 times more ([chapter 33](chapters/33_aom_light/README.md)). Independent tones at 795 nm lower ⟨n⟩ further, and cesium in the same lattice reaches <!--v:cesium_d1s-->0.0029<!--/v--> ([chapter 46](chapters/46_cesium/README.md)).

[The results](docs/RESULTS.md) give the values of every scheme and condition.

## Sensitivity to the apparatus

![The mean axial occupation of the configurations on the D2 line with one condition of the apparatus changed at a time, with the light optimized for each condition](images/conditions.png)

*__Fig. 5. Mean axial occupation under each condition of the apparatus.__ The moving cloud starts at 200/30 µK (radial/axial) on the D2 line, and one condition changes at a time. Every setting of the light is optimized for each condition. The EOMs are those of the cooling light. The clouds of ⁸⁵Rb hold 2.6 times the atoms, as they come from the same vapor.*

Impure light raises ⟨n⟩ of the clock pair most (Fig. 5). The stretched pair with one EOM stays at or below <!--v:fair_worst_sn-->0.0097<!--/v--> under each condition of the light and of the field. In a cloud of 10⁵ atoms the collisions between the atoms of a site raise ⟨n⟩ of every one of these configurations to <!--v:fair_least_a5-->0.032<!--/v--> or more. The rows for the next guided mode, LP₀₂, hold for the best launch of the two cooling beams. With the light for LP₀₁ alone other launches raise ⟨n⟩ of the clock pair to up to <!--v:launch_sums_cn_high-->0.088<!--/v--> ([chapter 19](chapters/19_guided_mode/README.md#the-launch-of-the-two-cooling-beams)), and an iris in front of each launch lens keeps it at <!--v:launch_iris_mean-->0.019<!--/v-->. In light optimized for the apparatus an empirical formula gives ⟨n⟩ of the clock pair within about <!--v:law_near-->15<!--/v--> percent from the returned light, its purity, the light in LP₀₂ and the number of atoms ([chapter 24](chapters/24_tolerances/README.md#empirical-formula-for-a-measured-apparatus)). [Limitations](docs/LIMITATIONS.md) gives every assumption and a test for it.

## Tests of the model

![The values of second calculations against those of the study, and the model over the measured values of nine published quantities](images/tests.png)

*__Fig. 6. Comparison of the model with second programs and published experiments.__ (a) Every value that a second program computed, against that of the study. The band is 20 percent wide on each side. (b) The model over the measurement for nine published quantities. The blue bars hold the range of the model where a parameter is open, for the cubic lattice its standard error, and the gray boxes the error of the measurement where it is stated.*

A second program holds the whole motion of an atom as a wave function in three dimensions. Over the atoms of <!--v:wave_cases-->39<!--/v--> sets of settings it gives <!--v:wave_ratio-->0.99 ± 0.05<!--/v--> times the ⟨n⟩ of the classical orbits that the study takes ([chapter 14](chapters/14_polarization/VALIDATION.md#d-the-motion-across-the-core-as-a-wave-function)). For EIT cooling in a flat lattice in free space ⟨n⟩ of the model is <!--v:ex_flat-->4 to 7<!--/v--> times the measured value, as that experiment lowered its probe at the end. The value measured for one ion lies above that of the model, which does not contain the heating by its trap ([both cases](docs/TESTING.md#second-programs-and-published-experiments)). In the experiment one more tone can test that the resonance follows the atoms ([chapter 43](chapters/43_claims/README.md#the-motion-across-the-core)).

After [the installation](START_HERE.md#running-the-checks) one command cools a cloud under conditions of your choice within a minute or two:

```bash
.venv/bin/python simulate.py --purity 10
```

The command [`experiment.py`](docs/TESTING.md#simulation-of-the-experiment) follows the same atoms through a whole run, from the molasses to the counts that read ⟨n⟩. [The model](docs/MODEL.md) states every equation on one page. [Testing the simulation](docs/TESTING.md) explains both programs and one of 80 lines without the code of the study. It also shows how to trace a number of a page to its source.

## EIT cooling and Raman pulses

![The lowest mean occupation of EIT cooling and of the Raman pulses in the same conditions of the apparatus, for three sources of light](chapters/37_best_scheme/images/fig1_against.png)

*__Fig. 7. EIT cooling and Raman pulses in the same conditions.__ Simulated ⟨n⟩ between 7 and 10 ms, with every setting optimized for each condition. (a) ⁸⁷Rb and (b) ⁸⁵Rb with light of the 780 nm laser through AOMs. (c) ⁸⁷Rb with one EOM for EIT cooling and a further laser for the pulses. A full symbol is the lowest ⟨n⟩ of a method, and an open circle the clock pair ([chapter 37](chapters/37_best_scheme/README.md)).*

Raman pulses also cool the atoms, in ideal conditions to a lower ⟨n⟩. They require a timed sequence, with a second laser far from the line or with light of the cooling laser through AOMs. In the light of the cooling laser ⟨n⟩ of the pulses approaches that of EIT cooling when this light is impure, the field scatters and atoms share their sites. The medians over the 32 sets of conditions are then <!--v:pulses_near_sets-->0.018<!--/v--> for the pulses and <!--v:eit_near_sets-->0.023<!--/v--> for EIT cooling with an EOM for each beam ([comparison](docs/RESULTS.md#eit-cooling-and-raman-pulses)).

## First experiment and applications

A run takes <!--v:seq_run-->56<!--/v--> ms after the loading of the trap, 10 ms of it with the cooling light ([chapter 41](chapters/41_sequences/README.md)). Two Raman sidebands measure ⟨n⟩, and a train of sixteen pulses gives the share of the excited atoms within a few percent ([the measurement](docs/MEASUREMENT.md)). In a whole simulated run at 20 dB the atoms reach ⟨n⟩ = <!--v:run_n_20-->0.045 ± 0.002<!--/v-->, and the corrected counts give <!--v:run_true_20-->0.043 ± 0.002<!--/v-->. The correction itself is uncertain by about 15 percent. [The first experiment](docs/FIRST_EXPERIMENT.md) gives ⟨n⟩ for each condition of the apparatus, follows the atoms from the molasses to the counts and gives the order of the measurements.

![The gain of five uses of the cloud over the cloud as loaded, after the cooling and with a further step, and the limit of each use](chapters/40_uses/images/fig1_uses.png)

*__Fig. 8. Gain of five applications.__ The gain over the cloud as loaded, with the values themselves, after 10 ms of cooling with one laser at 20 dB and with one further step.*

A sensor of heating can come first, since it works best with about <!--v:use_best_atoms-->2500<!--/v--> atoms. An atom interferometer has most of its gain at ⟨n⟩ = 0.1 and then needs cooling across the core. Experiments with motional states gain from every further cooling. A memory for light takes several 10⁵ atoms and a lattice of circular light ([chapter 39](chapters/39_circular_lattice/README.md)). [Applications](docs/APPLICATIONS.md) compares each use and its limit with published work, and [implementations](docs/IMPLEMENTATIONS.md) describes what each way to build the setup adds.

## Chapters

The [theory](theory/README.md) derives EIT cooling from the two-level atom to the D1 line of ⁸⁷Rb. Then <!--v:done_count-->forty-seven<!--/v--> chapters add one effect each and optimize the settings again. [The map of the chapters](chapters/README.md) orders them by <!--v:theme_count-->eight<!--/v--> themes:

[One atom on the fiber axis](chapters/README.md#one-atom-on-the-fiber-axis) · [The cloud in the core](chapters/README.md#the-cloud-in-the-core) · [The cooling light](chapters/README.md#the-cooling-light) · [Free tones and further couplings](chapters/README.md#free-tones-and-further-couplings) · [The lattice and the guided mode](chapters/README.md#the-lattice-and-the-guided-mode) · [Raman pulses](chapters/README.md#raman-pulses) · [The experiment](chapters/README.md#the-experiment) · [Applications and other atoms](chapters/README.md#applications-and-other-atoms)

<details>
<summary><b>The map of the chapters (Fig. 9)</b></summary>

![The chapters by theme, with a drawing of what each one adds and the mean axial occupation at its optimum](images/chapters.png)

*__Fig. 9. The chapters by theme.__ What each one adds to the model, and ⟨n⟩ at the end of the cooling at its optimum from 200/30 µK. The line below a value names any other condition.*

</details>

[Design choices](docs/DESIGN.md) gives the reason for every part of the scheme and [the open questions](docs/OPEN_QUESTIONS.md) lead beyond it. The [index](docs/INDEX.md) finds every figure.

## Related work

- [Rb 5S → 6S two-photon spectroscopy](https://github.com/MichelangeloDondi/Rb-5S-6S-analysis): spectra that I recorded at OIST, their model atom by atom, and the design of the next measurement.
- [Twinfit](https://github.com/MichelangeloDondi/twinfit): a Python package that fits all the measurements of an experiment jointly, shows where the model fails and tests proposed effects.

## Citation

- M. Dondi, *A design for EIT cooling of ⁸⁷Rb to the axial ground state in a hollow-core fiber*, version 3.3.0 (2026), https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling.

[`CITATION.cff`](CITATION.cff) gives the same reference, and [`CHANGELOG.md`](CHANGELOG.md) lists the contents of each [release](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/releases).

## Author

**Michelangelo Dondi.** Cooling, control and spectroscopy of atomic clouds through light-shift distributions. PhD candidate in AMO physics at the University of Bologna (project [CRYST³](https://www.cryst3.com)). Research fellow at the University of Florence from January 2027 (project [TICTOCGRAV](https://cordis.europa.eu/project/id/772126)).

michelangelo.dondi@unibo.it · [ORCID 0009-0006-9050-2881](https://orcid.org/0009-0006-9050-2881) · [Teaching materials](https://github.com/MichelangeloDondi/Geometria_dal_piano_allo_spazio) · [Research profile](https://github.com/MichelangeloDondi)

I co-developed the all-fiber 780 nm laser system of the experiment and obtained its first magneto-optical trap (October 2024). I designed and built a 1064 nm optical conveyor belt to carry the atoms into a hollow-core fiber. This repository was developed with the assistance of Claude Code and ChatGPT for coding, documentation and workflow support. The model, the analysis and the scientific decisions are my own.

## Acknowledgments

I thank Francesco Minardi and Marco Prevedelli for the supervision of my PhD and for scientific discussions. The experiment was built in CRYST³, which has received funding from the European Union's Horizon 2020 research and innovation programme under grant agreement No 964531. I thank our CRYST³ partners in Bordeaux for the loan of a fiber electro-optic modulator.

## License

MIT ([`LICENSE`](LICENSE)).
