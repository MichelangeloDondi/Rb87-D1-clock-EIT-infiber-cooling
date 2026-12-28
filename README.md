# A design for EIT cooling of ⁸⁷Rb to the axial ground state in a hollow-core fiber

[![tests](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/actions/workflows/tests.yml/badge.svg)](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/actions/workflows/tests.yml) [![release](https://img.shields.io/github/v/release/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling)](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/releases) ![Python 3.12](https://img.shields.io/badge/python-3.12-blue) [![license: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

I designed and built a 1064 nm optical conveyor belt to transport ⁸⁷Rb atoms into a hollow-core fiber. We have trapped atoms above the fiber tip and are testing transport into the core. I designed a scheme to cool these atoms inside the fiber by electromagnetically induced transparency (EIT), to the ground state of their motion along it. This study covers the light, the magnetic field, the control sequence and the measurement of the result.

![EIT cooling of ⁸⁷Rb atoms in the fiber lattice](images/concept.png)

*__Fig. 1. EIT cooling of ⁸⁷Rb atoms in the fiber lattice.__ (a) The control (+z, σ⁻) and the probe (−z, σ⁺) run along the fiber and the magnetic field B. The atoms sit in the sites of the lattice, at different distances r from the axis. (b) The computed excitation of the probe for one atom on the axis. The transition n = 1 → 0 samples it at +<!--v:concept_sideband-->299<!--/v--> kHz and cools. Its reverse heats and is <!--v:concept_ratio-->834<!--/v--> times weaker ([chapter <!--v:concept_chapter-->7<!--/v-->](chapters/07_f1_interference/README.md#the-two-paths-of-each-λ-system)). (c) The mean axial occupation ⟨n⟩ of the moving cloud against time for three designs.*

<p align="center">
<a href="docs/RESULTS.md"><img src="images/card_results.png" width="24%" alt="Results: every scheme and every condition"></a>
<a href="docs/TESTING.md"><img src="images/card_testing.png" width="24%" alt="Tests: one command, one minute"></a>
<a href="START_HERE.md"><img src="images/card_start.png" width="24%" alt="Run and extend: a guide and the open questions"></a>
<a href="latex/README.md"><img src="images/card_latex.png" width="24%" alt="Text and figures: LaTeX, PDF and vector figures"></a>
</p>

The motion along the fiber limits atom interferometers, motional states and whatever light from both ends writes into the atoms. Raman sideband cooling has brought ⁸⁵Rb in such a fiber to a mean axial occupation of 0.25, the lowest value measured there. To my knowledge EIT cooling has not been demonstrated in a hollow-core fiber yet. The model of this study holds every sublevel of the D1 and D2 lines and follows a cloud that moves through the core.

## The apparatus

The light at 780 nm comes from the all-fiber laser system that I co-developed ([Marchesini et al. 2024](https://doi.org/10.1364/OPTCON.525738)). I designed the optics that bring the lattice and the cooling light to both ends of the fiber, and I operate this apparatus. I built the microscope that images the fiber face, with which I align the light into the core.

![The path of the cooling light and the loading of the atoms](images/setup.png)

*__Fig. 2. The path of the cooling light and the loading of the atoms.__ (a) The optics I designed for the D2 line. The width of each line follows the logarithm of its power, for 70 percent coupled at each entry into the hollow core and 85 percent diffracted at each pass of the AOM ([details](docs/MODULATORS.md#the-path-of-the-cooling-light)). (b) The molasses and the lattice beams above the fiber tip, to scale ([details](docs/APPARATUS.md#optical-lattice-and-atom-loading)). (c) The computed spectrum of the light at the atoms, over an assumed detector noise. (d) The fiber face.*

<img src="images/apparatus/atoms_in_lattice_40ms.png" alt="⁸⁷Rb atoms trapped in the 1064 nm lattice above the fiber tip" width="480">

*__Fig. 3. ⁸⁷Rb atoms trapped in the 1064 nm lattice above the fiber tip,__ 40 ms after their loading, with the background subtracted. One camera pixel spans about 11 µm at the atoms ([drawing](tools/lattice_image.py)). Image from this apparatus, courtesy of L. Razzai and F. Nasoni.*

In a 50 cm test fiber outside vacuum 96 to 97 percent of the light sent to the fiber came out of it, once I had optimized the coupling. [The apparatus](docs/APPARATUS.md) describes the trap, the fiber and the guided light with photographs.

## Cooling with one laser

The design to build now cools the clock pair |1,−1⟩, |2,+1⟩ with the 780 nm laser of the laboratory, one electro-optic modulator (EOM) and an acousto-optic modulator (AOM) driven at <!--v:fair_drive_cn-->134<!--/v--> MHz. It takes a field of <!--v:fair_field_cn-->4.4<!--/v--> G that may err by a gauss. With its light optimized the atoms still trapped have a calculated **⟨n⟩ = <!--v:fair_ideal_cn-->0.016<!--/v-->** after 10 ms. Of the atoms on bound orbits at the start <!--v:fair_held_cn-->96<!--/v--> percent are then in the axial ground level and <!--v:fair_lost_cn-->2<!--/v--> percent are lost. The level F′ = 3 lies close to this light. Its light shifts keep the resonance that cools on the red sideband of the atoms across the core ([chapter 34](chapters/34_cooling_channels/README.md#the-rate-across-the-core)). A second EOM, in one of the two lattice beams, makes the Raman pulses that read ⟨n⟩ ([chapter 45](chapters/45_lattice_light/README.md)).

![The mean axial occupation of the configurations with one EOM, with two and with AOMs alone, for one and for several atoms in a site, and what each configuration takes](images/results.png)

*__Fig. 4. The configurations of EIT cooling__ by the EOMs of their cooling light. Each row names its pair of ground sublevels |F,m_F⟩, with every setting optimized for each case. (a) The calculated ⟨n⟩ of the moving cloud with one atom in a site, in pure light and at extinction ratios of 20 and 10 dB. The bars hold 68 percent of the likely apparatus, with the median as a line. The field repeats for the upper bar and varies by 10 mG from run to run for the lower one. (b) The same in pure light with several atoms in a site. (c) What each configuration takes, with the EOM of the pulses that read ⟨n⟩ counted. The field may err by the value given before ⟨n⟩ rises by half.*

The same laser and EOM cool the stretched pair |1,+1⟩, |2,+1⟩ to <!--v:fair_ideal_sn-->0.0068<!--/v--> in a field of 50 G that repeats within 10 mG. The clock pair comes first for this reason. In light of 10 dB the clock pair ends at <!--v:fair_dB10_cn-->0.064<!--/v--> and the stretched pair still at <!--v:fair_dB10_sn-->0.0085<!--/v-->. Its AOM works at <!--v:fair_drive_sn-->206<!--/v--> MHz, and with the drive of the clock pair it ends at <!--v:fair_same_aom-->0.0087<!--/v--> ([chapter 24](chapters/24_tolerances/README.md#the-aom-of-the-returned-beam)).

An EOM for each beam of the cooling light makes every tone independent. The two pairs reach <!--v:eq_d2_clock_aoms_pure-->0.011<!--/v--> and <!--v:eq_d2_stretched_aoms_pure-->0.0058<!--/v-->, and <!--v:eq_d2_clock_aoms_10-->0.023<!--/v--> and <!--v:eq_d2_stretched_aoms_10-->0.0086<!--/v--> at 10 dB. These values take fields of 23 to 50 G. AOMs alone make the same tones ([chapter 33](chapters/33_aom_light/README.md#an-electro-optic-modulator-for-each-beam)).

With a laser at 795 nm one more tone brings the clock pair to <!--v:free_d1_shifted-->0.0049<!--/v--> ([chapter 34](chapters/34_cooling_channels/README.md#a-tone-that-shifts-the-two-sublevels)). In circular lattice light the stretched pair ends at <!--v:use_circle_d1-->0.0034<!--/v--> ([chapter 39](chapters/39_circular_lattice/README.md#the-stretched-pair-in-circular-light)). Chapters from 13 on follow the first settings of the clock pair, which reach <!--v:best_tone-->0.027<!--/v--> ([chapter 13](chapters/13_second_drive/README.md)).

In a cloud of 10⁴ atoms an atom shares its site with 1.4 others on average, and their collisions give back heat (Fig. 4b). The collisions of ⁸⁵Rb heat less, and AOMs alone make its light. The same vapor gives 2.6 times more of its atoms. In the cloud that takes the place of 10⁵ atoms of ⁸⁷Rb its stretched pair ends at <!--v:vapor_85_D1_stretched_363-->0.020<!--/v--> on the D1 line, and that of ⁸⁷Rb at <!--v:vapor_87_D1_stretched_140-->0.034<!--/v--> ([both isotopes](chapters/33_aom_light/README.md#both-isotopes-from-the-same-vapor)). Cesium in the same lattice ends at <!--v:cesium_d1s-->0.0029<!--/v--> on its D1 line at 895 nm ([chapter 46](chapters/46_cesium/README.md)).

[Full results](docs/RESULTS.md) cover every scheme and condition.

## What limits the result

![The mean axial occupation of the configurations on the D2 line with one condition of the apparatus changed at a time, with the light optimized for each condition](images/conditions.png)

*__Fig. 5. What limits the result.__ ⟨n⟩ of the moving cloud from 200/30 µK (radial/axial) on the D2 line with one condition of the apparatus changed at a time. Every setting of the light is optimized for each condition. The EOMs are those of the cooling light. The clouds of ⁸⁵Rb hold 2.6 times the atoms, as they come from the same vapor.*

Impure light raises ⟨n⟩ of the clock pair most, to <!--v:fair_dB10_cn-->0.064<!--/v--> with one EOM for the cooling and to <!--v:eq_d2_clock_aoms_10-->0.023<!--/v--> with one for each beam (Fig. 5). Less returned light matters with one EOM alone. The stretched pair with one EOM stays at or below <!--v:fair_worst_sn-->0.011<!--/v--> under each condition of the light and of the field. In a cloud of 10⁵ atoms the collisions warm every one of these configurations to <!--v:fair_least_a5-->0.032<!--/v--> or more. An idle line of the EOM runs with the control, excites the dark sublevel and causes a third of ⟨n⟩ of the design ([chapter 32](chapters/32_free_tones/README.md)).

The returned light, the modes of the guided light, the temperature and the number of atoms in the core are not measured yet. In light optimized for each of 32 likely apparatus the clock pair with one EOM has a median of <!--v:fair_median_cn-->0.080<!--/v-->, with 68 percent of them between <!--v:fair_from_cn-->0.053<!--/v--> and <!--v:fair_to_cn-->0.12<!--/v-->. The stretched pair has <!--v:fair_median_sn-->0.032<!--/v-->. With an EOM for each beam the medians are <!--v:fair_median_ac-->0.037<!--/v--> and <!--v:fair_median_as-->0.025<!--/v-->. In a field that repeats, as in a magnetic shield, ⟨n⟩ of the stretched pair is lower by <!--v:fair_gain_sn-->6<!--/v--> ± <!--v:fair_gain_sn_error-->4<!--/v--> and <!--v:fair_gain_as-->18<!--/v--> ± <!--v:fair_gain_as_error-->4<!--/v--> percent ([chapter 24](chapters/24_tolerances/README.md#light-optimized-for-each-apparatus)). [Limitations](docs/LIMITATIONS.md) gives every assumption, its weight and a test for it.

## Tests of the model

![The values of second calculations against those of the study, and the model over the measured values of eight published quantities](images/tests.png)

*__Fig. 6. Second calculations and published experiments.__ (a) Every value that a second program computed, against that of the study. The band is 20 percent wide on each side. (b) The model over the measurement for eight published quantities. The blue bars hold the range of the model where the paper leaves a parameter open, for the cubic lattice its standard error, and the gray boxes the error of the measurement where it is stated.*

Second programs, some of them written from scratch, repeat the results. One of them holds the whole motion of an atom as a wave function in three dimensions. For both pairs of the D2 line with one EOM it gives <!--v:wave_ratio-->1.05 ± 0.08<!--/v--> times the ⟨n⟩ of the study ([chapter 14](chapters/14_polarization/VALIDATION.md#d-the-motion-across-the-core-as-a-wave-function)). Without an adjusted parameter the model reproduces the coherence of atoms in a fiber, and its range for Raman cooling in a fiber holds the measured value. Two published values of EIT cooling lie apart from it, for reasons that [the tests](docs/TESTING.md#second-programs-and-published-experiments) discuss. One more tone, 3 GHz from the light, can test in the experiment that the resonance follows the atoms across the core. It raises ⟨n⟩ of the moving cloud from <!--v:tone_none-->0.021<!--/v--> to <!--v:tone_far-->0.086<!--/v--> at 20 dB, while an atom at rest would stay cold ([chapter 43](chapters/43_claims/README.md#the-motion-across-the-core)). After [the installation](START_HERE.md#running-the-checks) one command cools a cloud under conditions of your choice within a minute or two:

```bash
.venv/bin/python simulate.py --purity 10
```

The command [`experiment.py`](docs/TESTING.md#the-whole-experiment-in-one-command) follows the same atoms through a whole run, from the molasses to the counts that read ⟨n⟩. [The model](docs/MODEL.md) states every equation on one page. [Testing the simulation](docs/TESTING.md) explains both programs and one of 80 lines without the code of the study. It also shows how to trace a number of a page to its source.

## EIT cooling and Raman pulses

Raman pulses cool as well. From a second laser far from the line they reach <!--v:pulses_far_ideal-->0.00051<!--/v--> with one atom in a site and pure light, against <!--v:eit_near_ideal-->0.0058<!--/v--> for the best EIT cooling with constant light on the D2 line. With light from the 780 nm laser through AOMs their lead shrinks. With impure light, a second guided mode, 10⁴ atoms and a scattering field together the pulses reach <!--v:pulses_near_all-->0.016<!--/v--> and EIT cooling <!--v:eit_near_all-->0.019<!--/v-->. The medians over 32 likely apparatus are <!--v:pulses_near_sets-->0.016<!--/v--> and <!--v:eit_near_sets-->0.025<!--/v--> ([comparison](docs/RESULTS.md#eit-cooling-and-raman-pulses)). EIT cooling takes one laser and constant light, and the pulses a timed sequence.

## Measurement and uses

A run takes <!--v:seq_run-->56<!--/v--> ms after the loading of the trap, 10 ms of it with the cooling light ([chapter 41](chapters/41_sequences/README.md)). The ratio of two Raman sidebands reads ⟨n⟩ with a bias that depends on the cooling itself. A train of sixteen pulses counts the excited atoms alike at every distance from the axis and gives their share within a few percent ([the measurement](docs/MEASUREMENT.md)).

![The gain of six uses of the cloud over the cloud as loaded, after the cooling and with a further step, and what limits each use then](chapters/40_uses/images/fig1_uses.png)

*__Fig. 7. Six uses of the cooled cloud.__ The gain over the cloud as loaded, with the values themselves, after 10 ms of cooling with one laser and with one further step.*

A slow release of the cooled atoms leaves <!--v:use_T_low-->77<!--/v--> nK along the fiber, and a pulse of an atom interferometer then moves <!--v:use_moved-->93<!--/v--> percent of the atoms on the axis. With the lattice off a Rydberg excitation then stays coherent for <!--v:use_ryd_low-->73<!--/v--> µs, against <!--v:use_ryd_loaded-->13<!--/v--> µs in the cloud as loaded ([chapter 40](chapters/40_uses/README.md#rydberg-excitation)). A memory for light needs one further step, a lattice of circular light. 90 percent of a pulse then come back up to <!--v:use_t_still-->87<!--/v--> ms, against <!--v:use_t_linear-->0.41<!--/v--> ms in linear light ([chapter 39](chapters/39_circular_lattice/README.md)). [Applications](docs/APPLICATIONS.md) and [implementations](docs/IMPLEMENTATIONS.md) set these uses beside published work.

## Chapters

The [theory](theory/README.md) derives EIT cooling from the two-level atom to the D1 line of ⁸⁷Rb. Then <!--v:done_count-->forty-six<!--/v--> chapters add one effect each and optimize the settings again. [The map of the chapters](chapters/README.md) orders them by <!--v:theme_count-->eight<!--/v--> themes:

[One atom on the fiber axis](chapters/README.md#one-atom-on-the-fiber-axis) · [The cloud in the core](chapters/README.md#the-cloud-in-the-core) · [The cooling light](chapters/README.md#the-cooling-light) · [Free tones and further couplings](chapters/README.md#free-tones-and-further-couplings) · [The lattice and the guided mode](chapters/README.md#the-lattice-and-the-guided-mode) · [Raman pulses](chapters/README.md#raman-pulses) · [The experiment](chapters/README.md#the-experiment) · [Uses and other atoms](chapters/README.md#uses-and-other-atoms)

<details>
<summary><b>The map of the chapters (Fig. 8)</b></summary>

![The chapters by theme, with a drawing of what each one adds and the mean axial occupation at its optimum](images/chapters.png)

*__Fig. 8. The chapters by theme.__ What each one adds to the model, and ⟨n⟩ after 10 ms at its optimum from 200/30 µK. The line below a value names any other condition.*

</details>

[Design choices](docs/DESIGN.md) gives the reason for every part of the scheme and [the open questions](docs/OPEN_QUESTIONS.md) lead beyond it. The [index](docs/INDEX.md) finds every figure.

## Related work

- [Rubidium 5S → 6S two-photon spectroscopy](https://github.com/MichelangeloDondi/Rb-5S-6S-analysis): I proposed, built and ran this experiment during a six-month visit to the unit of Professor Síle Nic Chormaic at OIST in 2025. Its analysis fits all the spectra jointly and plans with simulations how new measurements can improve and extend the results.
- [Twinfit](https://github.com/MichelangeloDondi/twinfit): I developed a Python package that automates joint fitting, residual diagnostics and tests of proposed physical corrections. It grew out of the difficulty of separating broadening mechanisms in rubidium spectra.

## Citation

- M. Dondi, *A design for EIT cooling of ⁸⁷Rb to the axial ground state in a hollow-core fiber*, version 3.0.0 (2026), https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling.

[`CITATION.cff`](CITATION.cff) gives the same reference, and [`CHANGELOG.md`](CHANGELOG.md) lists the contents of each [release](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/releases).

## Author

**Michelangelo Dondi.** Cooling, control and spectroscopy of atomic clouds through light-shift distributions. PhD candidate in AMO physics at the University of Bologna (project [CRYST³](https://www.cryst3.com)). Research fellow at the University of Florence from January 2027 (project [TICTOCGRAV](https://cordis.europa.eu/project/id/772126)).

michelangelo.dondi@unibo.it · [ORCID 0009-0006-9050-2881](https://orcid.org/0009-0006-9050-2881) · [Teaching materials](https://github.com/MichelangeloDondi/Geometria_dal_piano_allo_spazio) · [Research profile](https://github.com/MichelangeloDondi)

I co-developed the all-fiber 780 nm laser system of the experiment and obtained the first magneto-optical trap in Bologna (October 2024). I designed and built a 1064 nm optical conveyor belt to carry the atoms into a hollow-core fiber. This repository was developed with the assistance of Claude Code and ChatGPT for coding, documentation and workflow support. The model, the analysis and the scientific decisions are my own.

## Acknowledgments

I thank Francesco Minardi and Marco Prevedelli for the supervision of my PhD and for scientific discussions. The experiment is part of CRYST³, which has received funding from the European Union's Horizon 2020 research and innovation programme under grant agreement No 964531. I thank our CRYST³ partners in Bordeaux for the loan of a fiber electro-optic modulator.

## License

MIT ([`LICENSE`](LICENSE)).
