# A design for EIT cooling of ⁸⁷Rb to the axial ground state in a hollow-core fiber

[![tests](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/actions/workflows/tests.yml/badge.svg)](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/actions/workflows/tests.yml) [![release](https://img.shields.io/github/v/release/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling)](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/releases) ![Python 3.12](https://img.shields.io/badge/python-3.12-blue) [![license: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

Atoms in the hollow core of a fiber interact with guided light over centimeters. An optical lattice can hold them there away from the wall, as in the spectroscopy of strontium atoms by [Okaba et al. (2014)](https://doi.org/10.1038/ncomms5096). The motion of the atoms along the fiber limits atom interferometers and experiments with motional states. The light that cools this motion has to come along the fiber. Its intensity falls from the axis toward the wall, so that the light shifts of a moving atom change, and with them the frequency at which it cools.

Other methods have cooled rubidium atoms inside such fibers. Raman sideband cooling brought ⁸⁵Rb atoms to a mean axial occupation of ⟨n⟩ = 0.25 ([Leong et al. 2020](https://doi.org/10.1038/s41467-020-19030-2)), to my knowledge the lowest value measured there. Gray molasses and delta-kick cooling lowered the radial temperature to about 1 µK ([Wang et al. 2022](https://doi.org/10.1103/PhysRevResearch.4.L022058)).

I designed a scheme that cools the axial motion by electromagnetically induced transparency (EIT). To my knowledge EIT cooling has not been demonstrated in a hollow-core fiber. It was first shown with a trapped ion ([Roos et al. 2000](https://doi.org/10.1103/PhysRevLett.85.5547)). In guided light it has cooled cesium atoms near an optical nanofiber ([Pache et al. 2026](https://doi.org/10.1103/5l6x-4377)). This study is the simulation of the scheme and a design for the experiment.

The design to build now takes the light of one laser at 780 nm. In ideal conditions the atoms reach a calculated ⟨n⟩ = <!--v:fair_ideal_cn-->0.016<!--/v--> within 10 ms. Ideal conditions mean purely polarized light in one guided mode, of which half returns, in a steady field with one atom in each site.

Seven properties of the light, the lattice and the atoms are not known yet. The study draws 32 sets of them from [assumed ranges](chapters/24_tolerances/APPENDIX.md#c-the-apparatus) and optimizes the light for each set. At the most favorable launch of the two cooling beams into the fiber ⟨n⟩ lies between <!--v:fair_from_cn-->0.042<!--/v--> and <!--v:fair_to_cn-->0.099<!--/v--> in 68 percent of the sets. Averaged over all launches it lies between <!--v:fair_launch_from-->0.069<!--/v--> and <!--v:fair_launch_to-->0.15<!--/v-->. With an iris in front of each launch lens the calculated range is <!--v:launch_sets_from-->0.038<!--/v--> to <!--v:launch_sets_to-->0.067<!--/v--> ([chapter 47](chapters/47_launch/README.md#statistics-over-the-likely-conditions)).

I designed and built a 1064 nm optical conveyor belt to transport ⁸⁷Rb atoms into a hollow-core fiber. We have trapped atoms above the fiber tip and are testing transport into the core.

![EIT cooling of ⁸⁷Rb atoms in the fiber lattice](images/concept.png)

*__Fig. 1. EIT cooling along the fiber axis.__ (a) The control (+z, σ⁻) and the probe (−z, σ⁺) run along the fiber and the magnetic field B. The atoms are in the sites of the lattice, at different distances r from the axis. (b) The computed rate at which the probe excites an atom on the axis, over its rate S₀ on resonance without the control. The transition n = 1 → 0 samples it at +<!--v:concept_sideband-->299<!--/v--> kHz and cools. Its reverse heats and is <!--v:concept_ratio-->102<!--/v--> times weaker. (c) The mean axial occupation ⟨n⟩ of the moving cloud against time, in purely circular light and in light with an extinction ratio of 20 and of 10 dB, each with its optimized settings. Panels b and c hold for the design to build now, on the D2 line at 780 nm.*

<p align="center">
<a href="docs/RESULTS.md"><img src="images/card_results.png" width="24%" alt="Results: every scheme and every condition"></a>
<a href="docs/TESTING.md"><img src="images/card_testing.png" width="24%" alt="Tests: one command, one to three minutes"></a>
<a href="START_HERE.md"><img src="images/card_start.png" width="24%" alt="Run and extend: a guide and the open questions"></a>
<a href="latex/README.md"><img src="images/card_latex.png" width="24%" alt="Text and figures: LaTeX, PDF and vector figures"></a>
</p>

## The apparatus

The light at 780 nm comes from the all-fiber laser system that I co-developed ([Marchesini et al. 2024](https://doi.org/10.1364/OPTCON.525738)). I designed and built the optics of the conveyor belt, which bring the lattice to both ends of the fiber, and designed those that will bring the cooling light. I have operated this apparatus and built the microscope that images the fiber face, with which I align the light into the core.

![The path of the cooling light and the loading of the atoms](images/setup.png)

*__Fig. 2. Generation of the cooling light and loading of the atoms.__ (a) The optics I designed for the D2 line. The width of each line follows the logarithm of its power, for 70 percent coupled at each entry into the hollow core and 85 percent diffracted at each pass of the AOM ([details](docs/MODULATORS.md#the-path-of-the-cooling-light)). (b) The molasses and the lattice beams above the fiber tip, to scale ([details](docs/APPARATUS.md#optical-lattice-and-atom-loading)). (c) The computed spectrum of the light at the atoms for a resolution of 20 MHz and an assumed noise floor of 10⁻⁴, with the further lines of the two drives in gray. (d) The end face of the fiber, 316 µm wide with a hollow core of 49 µm.*

<img src="images/apparatus/atoms_in_lattice_40ms.png" alt="⁸⁷Rb atoms trapped in the 1064 nm lattice above the fiber tip" width="480">

*__Fig. 3. ⁸⁷Rb atoms trapped in the 1064 nm lattice above the fiber tip,__ 40 ms after their loading, with the background subtracted. The height z is measured from the lower edge of the image, and one camera pixel spans about 11 µm at the atoms ([drawing](tools/lattice_image.py)). Image from this apparatus, courtesy of L. Razzai and F. Nasoni.*

In a 50 cm test fiber outside vacuum I optimized the coupling until 96 percent of the 1064 nm light came out. The fiber in the vacuum chamber transmits less ([the guided mode](docs/APPARATUS.md#the-guided-mode)). [The apparatus](docs/APPARATUS.md) describes the trap, the fiber and the guided light with photographs.

## Cooling with one laser

The design to build now cools on the clock pair, the two ground sublevels |F,m_F⟩ = |1,−1⟩ and |2,+1⟩, whose transition depends little on the magnetic field. It takes the 780 nm laser of the laboratory, one electro-optic modulator (EOM) and an acousto-optic modulator (AOM) driven at <!--v:fair_drive_cn-->134<!--/v--> MHz.

The simulated clouds start at 200/30 µK (radial/axial). They hold the atoms that the trap binds, <!--v:kept_share-->52<!--/v--> percent of a thermal cloud at these temperatures in the core ([limitations](docs/LIMITATIONS.md#cloud-selection-in-chapters-8-to-10)). Of the atoms that the moving lattice should carry into the core <!--v:tr_followed-->98<!--/v--> percent are of this kind ([chapter 20](chapters/20_transport/README.md#the-cooling-of-the-carried-atoms)). In ideal conditions <!--v:fair_lost_cn-->2<!--/v--> percent of them are lost in 10 ms. The others have a calculated **⟨n⟩ = <!--v:fair_ideal_cn-->0.016<!--/v-->**, the mean from 7 to 10 ms of cooling. With the <!--v:hot_share-->0.8<!--/v--> percent that start in the highest axial levels, which the clouds leave out, ⟨n⟩ is <!--v:hot_clock_two-->0.017<!--/v--> ([chapter 14](chapters/14_polarization/VALIDATION.md#f-the-axial-levels)).

This light lies close to the level F′ = 3. The light shifts through this level keep the narrow cooling resonance within <!--v:follow_kHz-->18<!--/v--> kHz of the red sideband from the axis to 14 µm, where <!--v:follow_share-->85<!--/v--> percent of the atoms are at any time ([chapter 34](chapters/34_cooling_channels/README.md#the-rate-across-the-core)). The field of <!--v:fair_field_cn-->4.4<!--/v--> G may deviate by one gauss, so that the cooling needs no magnetic shield. The power of the returned beam has to stay constant within about 5 percent ([chapter 24](chapters/24_tolerances/README.md#tuning-parameters-of-the-light)). The Raman pulses that measure ⟨n⟩ require a second EOM, in one lattice beam, and a field that repeats within about 30 mG ([chapter 45](chapters/45_lattice_light/README.md)).

![The mean axial occupation of the configurations on the D2 line with one EOM, with two and with AOMs alone, and what each configuration takes](images/configurations.png)

*__Fig. 4. Configurations of EIT cooling with the laser at 780 nm.__ Each row has its pair of ground sublevels |F,m_F⟩, and every setting is optimized for each case. (a) The calculated ⟨n⟩ of the moving cloud with one atom in a site. The open symbols are clouds that start in every axial level. The bars hold 68 percent of the 32 sets of conditions and their median for the most favorable launch, in a field that repeats (upper bar) or varies by 10 mG from run to run (lower bar). The bar of ⁸⁵Rb holds for the varying field. The dashed line is the 0.25 that [Leong et al. (2020)](https://doi.org/10.1038/s41467-020-19030-2) measured after Raman sideband cooling of ⁸⁵Rb in a hollow-core fiber. (b) Devices and field of each configuration, with the EOM of the measurement included. An error of the field as large as the value under "held to" raises ⟨n⟩ by half.*

The stretched pair |1,+1⟩, |2,+1⟩ reaches a lower ⟨n⟩ with the same laser and EOM, in a field of 50 G that has to repeat within about 8 mG. [The results](docs/RESULTS.md) give the values of every configuration, also for the D1 line and for cesium.

## Sensitivity to the apparatus

![The mean axial occupation of the configurations on the D2 line with one condition of the apparatus changed at a time, with the light optimized for each condition](images/conditions.png)

*__Fig. 5. Mean axial occupation under each condition of the apparatus.__ The moving cloud starts at 200/30 µK (radial/axial) on the D2 line. One condition changes in each row, and five change together in the last one. Every setting of the light is optimized for each row. The EOMs are those of the cooling light. The clouds of ⁸⁵Rb hold 2.6 times the atoms, as they come from the same vapor.*

Three conditions raise ⟨n⟩ of the clock pair most (Fig. 5). They are impure light, light in the guided mode LP₀₂ and the collisions in a cloud of 10⁵ atoms. None of them is known for this apparatus, since the light inside the fiber and the number of atoms in the core are not measured yet.

The effect of LP₀₂ depends on how the two cooling beams enter the fiber, because this mode gives them different profiles. The rows of Fig. 5 hold for the best launch, at which the two profiles are equal. At the least favorable launch 1 percent in LP₀₂ raises ⟨n⟩ to <!--v:launch_sums_cn_high-->0.088<!--/v--> in light optimized for LP₀₁ alone ([chapter 19](chapters/19_guided_mode/README.md#the-launch-of-the-two-cooling-beams)). With an iris in front of each launch lens ⟨n⟩ is <!--v:launch_iris_mean-->0.019<!--/v--> on average ([chapter 47](chapters/47_launch/README.md)).

The initial temperature of the clouds is an upper estimate. The compression of the lattice on the way into the core should warm the atoms from about 4 µK to <!--v:tr_r-->100<!--/v-->/<!--v:tr_z-->17<!--/v--> µK ([chapter 20](chapters/20_transport/README.md)), and the clouds start at 200/30 µK.

Light left at the settings of the ideal conditions, with an rms error of 10 percent in its power, leaves a median ⟨n⟩ of <!--v:left_median-->1.6<!--/v--> over the 32 sets. The light therefore has to be optimized for the measured apparatus ([chapter 24](chapters/24_tolerances/README.md#unmeasured-properties-of-the-apparatus)). [Limitations](docs/LIMITATIONS.md) gives every assumption and a test for it.

## Tests of the model

![The values of second calculations against those of the study, and the model over the measured values of nine published quantities](images/tests.png)

*__Fig. 6. Comparison of the model with second programs and published experiments.__ (a) Every ⟨n⟩ that a second program computed against that of the study, and for the two-level atom the share of the atoms that a sweep transfers. The band is 20 percent wide on each side. The values of the wave functions come from 150 or 300 atoms for each set of settings, and a few hot atoms cause their scatter. (b) The model over the measurement for nine published quantities. The blue bars hold the range of the model where a parameter is open, for the three-dimensional lattice its standard error, and the gray boxes the error of the measurement where it is stated.*

A second program holds the whole motion of an atom as a wave function in three dimensions. Over the <!--v:wave_all-->6,150<!--/v--> atoms of <!--v:wave_cases-->39<!--/v--> sets of settings it gives <!--v:wave_ratio-->0.99 ± 0.05<!--/v--> times the ⟨n⟩ of the classical orbits that the study takes ([chapter 14](chapters/14_polarization/VALIDATION.md#d-the-motion-across-the-core-as-a-wave-function)). Two published values of ⟨n⟩ after EIT cooling disagree with the model (Fig. 6b). For atoms in a two-dimensional lattice in free space the model gives <!--v:ex_flat-->1.9 to 2.7<!--/v--> times the measured value, and for one trapped ion less than a fifth of it. [Testing the simulation](docs/TESTING.md#second-programs-and-published-experiments) gives the tests of possible causes.

After [the installation](START_HERE.md#running-the-checks) one command cools a cloud under conditions of your choice within a minute or two:

```bash
.venv/bin/python simulate.py --purity 10
```

[The model](docs/MODEL.md) states every equation on one page. [Testing the simulation](docs/TESTING.md) explains this program, a second one that follows a whole run and one of 80 lines without the code of the study.

## EIT cooling and Raman pulses

Raman pulses also cool the atoms, in ideal conditions to a lower ⟨n⟩. They require a timed sequence, with a second laser far from the line or with light of the cooling laser through AOMs. Over the 32 sets of conditions the median is <!--v:pulses_near_sets-->0.018<!--/v--> for the pulses in light of the cooling laser. The best configuration of EIT cooling is the stretched pair with an EOM for each beam and has <!--v:eit_near_sets-->0.023<!--/v-->. The design to build now has <!--v:fair_median_cn-->0.062<!--/v--> ([comparison](docs/RESULTS.md#eit-cooling-and-raman-pulses)).

## First experiment and applications

A run takes <!--v:seq_run-->56<!--/v--> ms after the loading of the trap, 10 ms of it with the cooling light ([chapter 41](chapters/41_sequences/README.md)). To predict its result, one simulation combines several imperfections. A quarter of the light returns at an extinction ratio of 20 dB, and the core holds 10⁴ atoms. The field varies by 10 mG from run to run, and the lattice heats the atoms. They reach ⟨n⟩ = <!--v:run_n_20-->0.045 ± 0.002<!--/v-->. The counts of the two Raman sidebands, corrected with a factor from the model, give <!--v:run_true_20-->0.043 ± 0.002<!--/v-->. [The first experiment](docs/FIRST_EXPERIMENT.md) gives ⟨n⟩ for each condition of the apparatus and the order of the measurements.

The cooled atoms can serve as a sensor of heating, in an atom interferometer and for experiments with motional states. [Applications](docs/APPLICATIONS.md) compares each use and its limit with published work, and [implementations](docs/IMPLEMENTATIONS.md) describes what each way to build the setup adds.

## Chapters

The [theory](theory/README.md) derives EIT cooling from the two-level atom to the D1 line of ⁸⁷Rb. Then <!--v:done_count-->forty-seven<!--/v--> chapters add one effect each and optimize the settings again. [The map of the chapters](chapters/README.md) orders them by <!--v:theme_count-->eight<!--/v--> themes:

[One atom on the fiber axis](chapters/README.md#one-atom-on-the-fiber-axis) · [The cloud in the core](chapters/README.md#the-cloud-in-the-core) · [The cooling light](chapters/README.md#the-cooling-light) · [Free tones and further couplings](chapters/README.md#free-tones-and-further-couplings) · [The lattice and the guided mode](chapters/README.md#the-lattice-and-the-guided-mode) · [Raman pulses](chapters/README.md#raman-pulses) · [The experiment](chapters/README.md#the-experiment) · [Applications and other atoms](chapters/README.md#applications-and-other-atoms)

<details>
<summary><b>The map of the chapters (Fig. 7)</b></summary>

![The chapters by theme, with a drawing of what each one adds and the mean axial occupation at its optimum](images/chapters.png)

*__Fig. 7. The chapters by theme.__ What each one adds to the model, and ⟨n⟩ at its optimum from 200/30 µK, after 10 ms up to chapter 10 and as the mean from 7 to 10 ms after it. The line below a value names any other condition.*

</details>

[Design choices](docs/DESIGN.md) gives the reason for every part of the scheme and [the open questions](docs/OPEN_QUESTIONS.md) lead beyond it. The [index](docs/INDEX.md) finds every figure.

## Related work

- [Rb 5S → 6S two-photon spectroscopy](https://github.com/MichelangeloDondi/Rb-5S-6S-analysis): spectra that I recorded at OIST, their model atom by atom, and the design of the next measurement.
- [Twinfit](https://github.com/MichelangeloDondi/twinfit): a Python package that fits all the measurements of an experiment jointly, shows where the model fails and tests proposed effects.

## Citation

- M. Dondi, *A design for EIT cooling of ⁸⁷Rb to the axial ground state in a hollow-core fiber*, version 3.3.2 (2027), https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling.

[`CITATION.cff`](CITATION.cff) gives the same reference, and [`CHANGELOG.md`](CHANGELOG.md) lists the contents of each [release](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/releases).

## Author

**Michelangelo Dondi.** Cooling, control and spectroscopy of atomic clouds through light-shift distributions. PhD candidate in AMO physics at the University of Bologna (project [CRYST³](https://www.cryst3.com)). Research fellow at the University of Florence from January 2027 (project [TICTOCGRAV](https://cordis.europa.eu/project/id/772126)).

michelangelo.dondi@unibo.it · [ORCID 0009-0006-9050-2881](https://orcid.org/0009-0006-9050-2881) · [Teaching materials](https://github.com/MichelangeloDondi/Geometria_dal_piano_allo_spazio) · [Research profile](https://github.com/MichelangeloDondi)

I co-developed the all-fiber 780 nm laser system of the experiment and obtained its first magneto-optical trap (October 2024). I designed and built a 1064 nm optical conveyor belt to carry the atoms into a hollow-core fiber. This repository was developed with the assistance of Claude Code and ChatGPT for coding, documentation and workflow support. The model, the analysis and the scientific decisions are my own.

## Acknowledgments

I thank Francesco Minardi and Marco Prevedelli for the supervision of my PhD and for scientific discussions. The experiment was built in CRYST³, which has received funding from the European Union's Horizon 2020 research and innovation programme under grant agreement No 964531. I thank our CRYST³ partners in Bordeaux for the loan of a fiber electro-optic modulator.

## License

MIT ([`LICENSE`](LICENSE)).
