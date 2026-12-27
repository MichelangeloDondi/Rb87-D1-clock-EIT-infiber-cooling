# A design for EIT cooling of ⁸⁷Rb to the axial ground state in a hollow-core fiber

[![tests](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/actions/workflows/tests.yml/badge.svg)](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/actions/workflows/tests.yml) [![release](https://img.shields.io/github/v/release/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling)](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/releases) ![Python 3.12](https://img.shields.io/badge/python-3.12-blue) [![license: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

I designed and built a 1064 nm optical conveyor belt to transport ⁸⁷Rb atoms into a hollow-core fiber. We have trapped atoms above the fiber tip and are testing transport into the core. I designed a scheme to cool these atoms inside the fiber by electromagnetically induced transparency (EIT), to the ground state of their motion along it. This study covers the light, the magnetic field, the control sequence and the measurement of the result.

![EIT cooling of ⁸⁷Rb atoms in the fiber lattice](images/concept.png)

*__Fig. 1. EIT cooling of ⁸⁷Rb atoms in the fiber lattice.__ (a) The control (+z, σ⁻) and the probe (−z, σ⁺) run along the fiber and the magnetic field B. The atoms sit in the sites of the lattice, at different distances r from the axis. (b) The computed excitation of the probe for one atom on the axis. The transition n = 1 → 0 samples it at +<!--v:concept_sideband-->299<!--/v--> kHz and cools. Its reverse heats and is <!--v:concept_ratio-->834<!--/v--> times weaker ([chapter <!--v:concept_chapter-->7<!--/v-->](chapters/07_f1_interference/README.md#the-two-paths-of-each-λ-system)). (c) The mean axial occupation ⟨n⟩ of the moving cloud against time for three designs.*

The motion along the fiber limits atom interferometers, motional states and whatever light from both ends writes into the atoms ([applications](docs/APPLICATIONS.md)). Raman sideband cooling has brought ⁸⁵Rb in such a fiber to a mean axial occupation of 0.25, the lowest value measured there ([comparison](docs/APPLICATIONS.md#comparison-with-measured-raman-sideband-cooling)). EIT cooling has brought trapped ions and neutral atoms near the motional ground state, also in optical lattices ([Sect. T.1](theory/two_level_atom.md#t1-motivation)). This study proposes it for the axial motion inside the fiber. The model holds every sublevel of the D1 and D2 lines and follows a cloud that moves through the core.

## The apparatus

The light at 780 nm comes from the all-fiber laser system that I co-developed ([Marchesini et al. 2024](https://doi.org/10.1364/OPTCON.525738)). I designed the optics that bring the lattice and the cooling light to both ends of the fiber, and I operate this apparatus. I built the microscope that images the fiber face, with which I align the light into the core.

![The path of the cooling light and the loading of the atoms](images/setup.png)

*__Fig. 2. The path of the cooling light and the loading of the atoms.__ (a) The optics I designed for the D2 line. The width of each line follows the logarithm of its power, for 70 percent coupled at each entry into the hollow core and 85 percent diffracted at each pass of the AOM ([details](docs/MODULATORS.md#the-path-of-the-cooling-light)). (b) The molasses and the lattice beams above the fiber tip, to scale ([details](docs/APPARATUS.md#optical-lattice-and-atom-loading)). (c) The computed spectrum of the light at the atoms, over an assumed detector noise. (d) The fiber face.*

![⁸⁷Rb atoms trapped in the 1064 nm lattice above the fiber tip](images/apparatus/atoms_in_lattice_40ms.png)

*__Fig. 3. ⁸⁷Rb atoms trapped in the 1064 nm lattice above the fiber tip,__ 40 ms after their loading, with the background subtracted. One camera pixel spans about 11 µm at the atoms ([drawing](tools/lattice_image.py)). Image courtesy of L. Razzai and F. Nasoni, University of Bologna.*

In a 50 cm test fiber outside vacuum 96 to 97 percent of the light sent to the fiber came out of it, once I had optimized the coupling. [The apparatus](docs/APPARATUS.md) has more photographs and the analysis of the guided mode.

## Cooling with one laser

The design to build now cools the clock pair |1,−1⟩, |2,+1⟩ with the 780 nm laser of the laboratory, one electro-optic modulator (EOM) and one acousto-optic modulator (AOM). It takes a field of 3.23 G that may err by a gauss. After 10 ms the atoms still trapped have a calculated **⟨n⟩ = <!--v:best_tone-->0.027<!--/v-->**. Of all the atoms at the start <!--v:design_ground-->95 percent<!--/v--> are then in the axial ground level and <!--v:design_lost-->3 percent<!--/v--> are lost. With every setting of this light optimized again, the AOM at <!--v:eq_aom-->134<!--/v--> MHz in place of 99 MHz, ⟨n⟩ falls to <!--v:eq_d2_clock_eom_pure-->0.016<!--/v-->. At an extinction ratio of 20 dB it falls from 0.041 to <!--v:eq_d2_clock_eom_20-->0.023<!--/v--> ([chapter 14](chapters/14_polarization/README.md#every-configuration-optimized-alike)).

![The mean axial occupation of the best configurations of ⁸⁷Rb and of ⁸⁵Rb in pure light, at 20 dB and over the unmeasured apparatus, and what each configuration adds to the laboratory](images/results.png)

*__Fig. 4. The configurations of EIT cooling.__ Each row names the light and the ground sublevels |F,m_F⟩ that it joins. The first row is the design to build now at its settings. The others have every setting optimized for each case. (a) The calculated ⟨n⟩ of the moving cloud with one atom in a site, in pure light and at extinction ratios of 20 and 10 dB. The band holds 68 percent of the apparatus that the laboratory may have, with the median as a line. (b) The same in pure light with several atoms in a site. (c) The additions to a 780 nm laser, an EOM with one drive, an AOM in double pass and a pair of coils. The level counts them. The field may err by the value given before ⟨n⟩ rises by half.*

The same laser and modulators cool the stretched pair |1,+1⟩, |2,+1⟩ in a field of 50 G against the forward beam that repeats within 10 mG, without the quarter-wave plate behind the AOM. At an extinction ratio of 10 dB this pair ends at <!--v:eq_d2_stretched_eom_10-->0.0089<!--/v--> and the clock pair at <!--v:eq_d2_clock_eom_10-->0.062<!--/v--> ([chapters 14](chapters/14_polarization/README.md) and [17](chapters/17_stretched_pair/README.md)).

With an AOM for each tone in place of the EOM the two pairs end at <!--v:eq_d2_clock_aoms_pure-->0.012<!--/v--> and <!--v:eq_d2_stretched_aoms_pure-->0.0052<!--/v--> in pure light, and at <!--v:eq_d2_clock_aoms_10-->0.024<!--/v--> and <!--v:eq_d2_stretched_aoms_10-->0.0097<!--/v--> at 10 dB ([chapters 32](chapters/32_free_tones/README.md) and [33](chapters/33_aom_light/README.md)). In pure light a program of the tones takes them to <!--v:program_clock-->0.0093<!--/v--> and <!--v:program_stretched-->0.0040<!--/v--> ([chapter 38](chapters/38_changing_light/README.md)). Six AOMs make these tones from one laser, and five do for ⁸⁵Rb.

With a laser at 795 nm one more tone far from resonance brings the clock pair of the D1 line to <!--v:free_d1_shifted-->0.0049<!--/v-->. It shifts the two sublevels apart and cools at every distance from the axis ([chapter 34](chapters/34_cooling_channels/README.md#a-tone-that-shifts-the-two-sublevels)). Circular lattice light does the same for the stretched pair. With one laser this pair ends at <!--v:use_circle_d1-->0.0034<!--/v-->, and with an AOM for each tone at <!--v:use_circle_free-->0.0026<!--/v--> ([chapter 39](chapters/39_circular_lattice/README.md#the-stretched-pair-in-circular-light)). A second control brings the clock pair of this line to <!--v:tripod-->0.0099<!--/v--> ([chapter 44](chapters/44_tripods/README.md)).

These values hold for one atom in each site. In a cloud of 10⁴ atoms an atom has 1.4 partners in its site, and in one of 10⁵ atoms 14. Their collisions give back heat (Fig. 4b). With light optimized for them the clock pair with one EOM ends at <!--v:oc_d2_clock_eom_1.4-->0.022<!--/v--> and <!--v:oc_d2_clock_eom_14-->0.060<!--/v-->, and the stretched pair with AOMs at <!--v:oc_d2_stretched_aoms_1.4-->0.011<!--/v--> and <!--v:oc_d2_stretched_aoms_14-->0.032<!--/v-->.

## What limits the result

![The mean axial occupation of the design to build now with one condition changed at a time, with what removes each limit and what each improvement takes](images/budget.png)

*__Fig. 5. The limits of the design to build now.__ ⟨n⟩ of the moving cloud from 200/30 µK (radial/axial) with one condition changed at a time. The vertical line is the design itself, with one atom in each site, pure light in the LP₀₁ mode and half of the light returned.*

An idle line of the EOM runs with the control, excites the dark sublevel and causes a third of ⟨n⟩ ([chapter 32](chapters/32_free_tones/README.md)). Impure light harms the clock pair most, and the stretched pair in 50 G tolerates it. [The results in full](docs/RESULTS.md#residual-heating) also give the sources of residual heat for a single atom.

The returned light, the modes of the guided light, the temperature and the number of atoms in the core are not measured yet. Drawn from their likely ranges, they give the clock pair a median of <!--v:ap_median_tone-->0.14<!--/v--> with 68 percent of the cases between <!--v:ap_low_tone-->0.074<!--/v--> and <!--v:ap_high_tone-->0.23<!--/v-->. The coupling into the fiber decides most of this spread, so that it is the first thing to measure ([chapter 24](chapters/24_tolerances/README.md)). Light optimized for a quarter of the returned light still brings the clock pair to <!--v:ret_quarter-->0.023<!--/v--> ([chapter 16](chapters/16_light_powers/README.md)).

## The depth of the lattice

![The mean axial occupation of the schemes against the depth and the wavelength of the lattice, with the light optimized in each lattice and with the light held, and the depths that each scheme tolerates with its light held](images/depth.png)

*__Fig. 6. Robustness to the lattice.__ ⟨n⟩ from 200/30 µK (a) and (b) against the depth at 1064 nm and (c) against the wavelength at the depth of the study. The thick lines have every setting of the light optimized in each lattice, and the thin lines keep the tones of the study. (d) The depths within which ⟨n⟩ with the light held stays below 1.5 times its value at the depth of the study.*

With its light optimized a deeper lattice cools as well or better (Fig. 6a and b). From 0.25 to 2 W per beam ⟨n⟩ of the clock pair on the D2 line stays between <!--v:lat_range_lo_d2c-->0.015<!--/v--> and <!--v:lat_range_hi_d2c-->0.018<!--/v-->. The pulses on |1,−1⟩ are the exception and rise from <!--v:lat_at_0.125_end-->0.00034<!--/v--> at 0.125 W to <!--v:lat_at_2_end-->0.0011<!--/v--> at 2 W.

With its light held the design to build now bears a depth lower by <!--v:lat_tol_lo_now-->17<!--/v--> or higher by <!--v:lat_tol_hi_now-->27<!--/v--> percent (Fig. 6d). The sidebands of the thermometry give the depth within a few percent, after which the light can be set for it ([chapter 28](chapters/28_lattice_map/README.md)).

## Noise and what removes it

![The amplitude of ten kinds of noise that each scheme bears, over that of the most sensitive scheme, with what a laboratory has without and with a remedy](chapters/42_noise/images/fig1_budget.png)

*__Fig. 7. What each scheme bears.__ The amplitude of ten kinds of noise at which ⟨n⟩ rises by half, over that of the most sensitive scheme, which the row names. The gray arrows lead from a laboratory without the technique to one with it, both assumed.*

Four demands remain, and common equipment meets each of them with one technique ([chapter 42](chapters/42_noise/README.md)). A lock to a line of rubidium keeps the laser within <!--v:tol_laser-->2.3<!--/v--> MHz. Two servos hold the ratio of the strong tones of the clock pair within <!--v:tol_ratio-->6<!--/v--> percent. A trigger on the mains and a calibration between the runs hold the field of the stretched pair within <!--v:tol_field-->9<!--/v--> mG. One laser for both lattice beams, over equal paths, keeps their relative phase below <!--v:tol_phase-->−125<!--/v--> dBc/Hz at 300 kHz.

## EIT cooling and Raman pulses

![The mean occupation of both methods for one atom in a site, in laboratories with errors, in a cloud of ten thousand atoms and in published experiments](chapters/37_best_scheme/images/fig1_answers.png)

*__Fig. 8. The two methods__ from 200/30 µK. The first four rows hold one atom in each site and exact light, laboratories with errors of 5 percent and 10 mG (medians and 68 percent of them) and clouds of 10⁴ and of 10⁵ atoms. The last two hold the model with the light of two published experiments, read as they are read, and the values measured in one group.*

Raman pulses of about 20 µs cover the sidebands of nearly all the atoms that move through the core. One atom in a site ends at <!--v:pulses_one-->0.00051<!--/v--> with these pulses and at <!--v:free_d2_stretched-->0.0052<!--/v--> with EIT cooling on the D2 line. Pulses on |1,0⟩ → |2,0⟩ stay below 0.004 in light of 10 dB and in a field that scatters by 100 mG. In a cloud of 10⁴ atoms the atoms of a site collide. With light optimized for this cloud the two methods end at <!--v:shared_end-->0.0052<!--/v--> and <!--v:shared_stretched-->0.011<!--/v--> ([chapter 37](chapters/37_best_scheme/README.md)). With 10⁵ atoms they end at <!--v:many_end-->0.026<!--/v--> and <!--v:many_stretched-->0.032<!--/v-->. The stretched pair of the D1 line in circular lattice light ends at <!--v:use_circle_few-->0.0070<!--/v--> and <!--v:use_circle_many-->0.025<!--/v--> in these two clouds, so that EIT cooling reaches the pulses in the denser one.

EIT cooling takes one laser and constant light. To my knowledge it has not been demonstrated in such a fiber yet. From 400/60 µK its stretched pair cools about as fast as the pulses in the first two milliseconds. The pulses come from a second laser in a timed sequence, which the measurement below uses as well. The two methods combine. Ten cycles of pulses after the EIT cooling of Fig. 4 lower its ⟨n⟩ from <!--v:then_before-->0.025<!--/v--> to <!--v:then_after-->0.0020<!--/v-->.

The model follows the spectra of the Raman cooling published for a hollow-core fiber. It was also tested on one atom with its whole density matrix and on clouds whose whole motion is a wave function in three dimensions ([chapter 36](chapters/36_raman_cooling/README.md#tests-of-the-model)).

## One run of the experiment

![The outputs of the control system during one run, from the molasses in the lattice to the two counts](chapters/41_sequences/images/fig1_run.png)

*__Fig. 9. One run.__ Each row is an output of the control system, over its largest value. The five windows have times of their own. The loading of the trap before the first window takes a second, which is assumed.*

A run takes <!--v:seq_run-->56<!--/v--> ms after the loading of the trap. The lattice carries the atoms into the core within <!--v:seq_transport-->24<!--/v--> ms, and the cooling light is on for 10 ms. The clock pair can cool as soon as the atoms arrive, while the coils still settle. A laboratory that begins with errors in every knob finds its settings within ten runs of 10⁴ atoms ([chapter 41](chapters/41_sequences/README.md)).

The usual ratio of two Raman sidebands favors the atoms near the axis and so depends on the cooling itself. A train of sixteen cycles of pulses counts the atoms above the ground level alike at every distance from the axis. Three runs with this train give their share within a few percent ([chapter 35](chapters/35_repeated_pulses/README.md)). Every sequence is a table that a control system can read ([format](chapters/41_sequences/README.md#a-file-for-the-control-system)).

## From a reading to a claim

![The reading of five estimators over the true value in 64 simulated apparatus, for the clock pair and the stretched pair, and the share of excited atoms at the addressed sublevel over that of all the atoms](chapters/43_claims/images/fig3_estimators.png)

*__Fig. 10. The bias and the spread of five estimators__ in 64 simulated apparatus with unknown properties. Each small symbol is one apparatus. The large symbols are medians, with bars that hold 68 percent.*

A second measurement lowers the lattice within 2 ms, so that each axial level becomes a range of velocities. Swept Raman pulses count the atoms in two of these ranges. A known step of the lattice before it excites a known share of the atoms and calibrates the counts. This estimator and the train lie within 3 percent of the true share of excited atoms, without a factor from a model. The ratio of the sidebands reads 10 to 14 percent too low.

With 10⁵ atoms both measurements together give this share for the design to build now within <!--v:claim_design-->3<!--/v--> percent, and one of 0.0020 within <!--v:claim_after-->24<!--/v--> percent. [Chapter 43](chapters/43_claims/README.md) also gives the order of the runs against drifts. For each claim of the experiment it states the number of atoms that it needs and the result that would refute it.

## Pulses with the light of the lattice

![The share of the atoms of each axial level that one sweep moves to F = 2 against the power of the second beam, and that of n = 1 against an error of its frequency for three initial temperatures](chapters/45_lattice_light/images/fig2_sweeps.png)

*__Fig. 11. The atoms that one sweep of the lattice light moves__ from |1,−1⟩ to |2,−1⟩. (a) From each axial level against the power in the resonant line of the second beam, for sweeps of 2 ms and of 1 ms. (b) From n = 1 against an error of the frequency, for 10 mW, 2 ms and three initial temperatures.*

The laser of the lattice can give the pulses of the measurement in place of a second laser near the D2 line. A second beam at 1064 nm has one line 6.8 GHz from the lattice and the crossed linear polarization. With 30 mW of it in the core one sweep over the red sidebands moves <!--v:ll_one-->22<!--/v--> percent of the atoms in n = 1. Of those in n = 0 it moves fewer than 0.01 percent. A measurement with 10⁵ atoms then gives the share of the excited atoms within <!--v:ll_limit-->7<!--/v--> percent. The same sweeps cool, slower than the other methods, and a microwave can replace them in a lattice of turned polarizations ([chapter 45](chapters/45_lattice_light/README.md)).

## Uses of the cooled cloud

![The gain of six uses of the cloud over the cloud as loaded, after the cooling and with a further step, and what limits each use then](chapters/40_uses/images/fig1_uses.png)

*__Fig. 12. Six uses of the cooled cloud.__ The gain over the cloud as loaded, with the values themselves, after 10 ms of cooling with one laser and with one further step.*

A slow release of the cooled atoms leaves <!--v:use_T_low-->77<!--/v--> nK along the fiber. A pulse of an atom interferometer then moves <!--v:use_moved-->93<!--/v--> percent of the atoms on the axis. The atoms also sense the noise of the light that holds them ([chapter 40](chapters/40_uses/README.md)).

A memory for light depends on the motion across the core, which this cooling leaves as it is. Circular lattice light at <!--v:use_zero-->5.25<!--/v--> G removes the light shift that limits it. 90 percent of a pulse then come back up to <!--v:use_t_still-->87<!--/v--> ms, against <!--v:use_t_linear-->0.41<!--/v--> ms in linear light, and the atoms cool as well as before ([chapter 39](chapters/39_circular_lattice/README.md)).

[Applications](docs/APPLICATIONS.md) sets these uses beside published experiments and says what each of them still lacks. [Implementations](docs/IMPLEMENTATIONS.md) compares eight ways to build the setup.

## Photographs of the trap and of the guided light

[The apparatus](docs/APPARATUS.md) describes the trap, the fiber and the analysis of these images.

<details>
<summary><b>The trap, the fiber face and the guided light (Figs. 13 to 18)</b></summary>

![The magneto-optical trap through a viewport of the vacuum chamber](images/apparatus/mot_chamber_viewport.jpg)

*__Fig. 13. The magneto-optical trap, through a viewport of the vacuum chamber.__ The thin straight line is a resonant 780 nm beam focused on the trap. It marked the axis on which the photodiode that monitors the trap and its collection lens were aligned.*

![The fiber face, under my microscope and a second camera](images/apparatus/fiber_face.png)

*__Fig. 14. The fiber face.__ (a) Guided 1064 nm light in the test fiber of Fig. 15 under my microscope. (b) The core under a second camera ([processing](docs/APPARATUS.md#independent-imaging-of-the-test-fiber)). (c) The core in LED light under my microscope ([dimensions](docs/APPARATUS.md#the-guided-mode)).*

The fiber in the vacuum chamber is about 1.5 m long. I designed and characterized the coupling at both of its ends and aligned it under a horizontal microscope of about 40× magnification, with the transmitted power read in real time. Its transmission includes the coupling at both ends, so that it does not locate the loss ([guided mode](docs/APPARATUS.md#the-guided-mode)). I photographed the light of the test fiber with the laser set to 6.5 W (Figs. 14 and 15) and to 10 W (Figs. 16 and 17). The power in the fiber was much lower, so that the camera did not saturate.

![The guided 1064 nm light, against a Gaussian and a rounded hexagonal mode, with the residuals of both fits](images/apparatus/profiles/6.5W__20_3d.png)

*__Fig. 15. The guided 1064 nm light at 96 to 97 percent transmission, against a Gaussian and a flat-topped hexagonal mode with rounded corners.__ The photograph (a to c), the two fits (d and e) and their residuals (f and g) ([details](docs/APPARATUS.md#transverse-intensity-profile)).*

![The profile of the guided light along six cuts, with the laser at 6.5 W](images/apparatus/profiles/6.5W__20.png)

*__Fig. 16. The guided light along six cuts, with the laser at 6.5 W.__ (a) The fitted hexagons and the cuts. (b to i) The residuals and the intensity along each cut.*

![The guided light with the laser at 10 W, in three dimensions](images/apparatus/profiles/10W__3_3d.png)

*__Fig. 17. The guided light with the laser at 10 W, against a Gaussian and a flat-topped hexagonal mode with rounded corners.__ As Fig. 15.*

![The profile of the guided light along six cuts, with the laser at 10 W](images/apparatus/profiles/10W__3.png)

*__Fig. 18. The guided light along six cuts, with the laser at 10 W.__ As Fig. 16.*

</details>

## Where to go from here

- [The results in full](docs/RESULTS.md) and the [limitations](docs/LIMITATIONS.md) give every configuration, its assumptions and a test for each of them.
- [Start here](START_HERE.md) leads from a fresh clone to a chapter of your own and to the [first measurements](docs/APPLICATIONS.md#experimental-steps).
- [The theory](theory/README.md) derives the dark state, the cooling rates and the shifts of the sublevels.
- [Design choices](docs/DESIGN.md) gives the reason for every part of the scheme.

## Chapters

The theory and <!--v:done_count-->forty-five<!--/v--> chapters are done. Each chapter adds one effect to the model and optimizes the settings again. [Optima of the chapters](docs/CHAPTERS.md) shows how the settings move.

<details>
<summary><b>The chapters by part (Fig. 19)</b></summary>

![The chapters, with a drawing of what each one adds and the mean axial occupation at its optimum](images/chapters.png)

*__Fig. 19. The chapters.__ What each one adds to the model, and ⟨n⟩ after 10 ms at its optimum from 200/30 µK. A card names any other condition, such as a start at 400/60 µK or one percent of the light in LP₀₂.*

<!-- begin chapters -->
**Part I. EIT cooling of one atom on the fiber axis.**

[Theory](theory/README.md) · [1. Three-level model](chapters/01_three_level/README.md) · [2. Lattice-site motion](chapters/02_lattice_motion/README.md) · [3. D1 manifold](chapters/03_d1_manifold/README.md) · [4. Single-laser tone generation](chapters/04_eom_aom/README.md) · [5. Zeeman and Stark shifts](chapters/05_stark_zeeman/README.md)

**Part II. Dark states and the magnetic field.**

[6. Second dark resonance](chapters/06_second_dark_state/README.md) · [7. F′ = 1 interference](chapters/07_f1_interference/README.md)

**Part III. A thermal cloud in the core.**

[8. Frozen three-dimensional cloud](chapters/08_cloud/README.md) · [9. Radial motion](chapters/09_radial_motion/README.md) · [10. Quantum trajectories](chapters/10_trajectories/README.md)

**Part IV. The D2 line and optical pumping.**

[11. The D2 line](chapters/11_d2_line/README.md) · [12. Optical pumping with an additional laser](chapters/12_pump_laser/README.md) · [13. Optical pumping by a second tone on the EOM](chapters/13_second_drive/README.md) · [14. Polarization purity](chapters/14_polarization/README.md)

**Part V. The cloud in the laboratory.**

[15. Raman thermometry](chapters/15_raman_thermometry/README.md) · [16. Returned light and lattice power](chapters/16_light_powers/README.md) · [17. A stretched pair in a tilted field](chapters/17_stretched_pair/README.md) · [18. Initial temperature and a second drive tone](chapters/18_initial_temperature/README.md) · [19. Light in two guided modes](chapters/19_guided_mode/README.md) · [20. Loading and transport](chapters/20_transport/README.md) · [21. The anti-trapped excited state](chapters/21_anti_trapping/README.md)

**Part VI. The lattice, the density and the tolerances.**

[22. The trapping wavelength](chapters/22_trapping_wavelength/README.md) · [23. The atomic density](chapters/23_density/README.md) · [24. Tolerances and tuning](chapters/24_tolerances/README.md) · [25. Lattice in the LP₀₂ mode](chapters/25_lp02_lattice/README.md) · [26. An optically thick cloud](chapters/26_optical_depth/README.md) · [27. Dark states and standing waves](chapters/27_dark_states/README.md) · [28. Wavelength and power of the lattice](chapters/28_lattice_map/README.md) · [29. Magnetic noise and lattice polarization](chapters/29_field_noise/README.md)

**Part VII. Raman light.**

[30. Raman thermometry in impure light](chapters/30_thermometry_claims/README.md)

**Part VIII. Another isotope.**

[31. ⁸⁵Rb in the same lattice](chapters/31_rubidium85/README.md)

**Part IX. Light from acousto-optic modulators alone.**

[32. Light with free tones](chapters/32_free_tones/README.md) · [33. Light from acousto-optic modulators alone](chapters/33_aom_light/README.md) · [34. Two and three cooling channels](chapters/34_cooling_channels/README.md)

**Part X. Raman pulses, measurement and cooling.**

[35. Raman thermometry by repeated pulses](chapters/35_repeated_pulses/README.md) · [36. Raman sideband cooling of the same cloud](chapters/36_raman_cooling/README.md) · [37. The best scheme for each condition](chapters/37_best_scheme/README.md)

**Part XI. Light that changes in time.**

[38. Light that changes during the cooling](chapters/38_changing_light/README.md)

**Part XII. Uses of the cooled cloud.**

[39. A lattice of circular light](chapters/39_circular_lattice/README.md) · [40. Uses of the cooled cloud](chapters/40_uses/README.md)

**Part XIII. The experiment.**

[41. The sequences of the experiment](chapters/41_sequences/README.md) · [42. Noise and its mitigation](chapters/42_noise/README.md) · [43. From a reading to a claim](chapters/43_claims/README.md)

**Part XIV. A third ground sublevel.**

[44. Tripods and double EIT](chapters/44_tripods/README.md)

**Part XV. The light of the lattice.**

[45. Raman pulses with the light of the lattice](chapters/45_lattice_light/README.md)
<!-- end chapters -->

</details>

The [planned chapters](docs/planned/README.md) add the effects that the model still omits.

## Reproduction and tests

Every chapter stores its results. [`run_checks.py`](run_checks.py) checks that the code still gives them and that every page and figure shows them, also on GitHub at every push. Independent code, written from scratch, returns two of the chapters and reproduces two published results ([chapter 1](chapters/01_three_level/VALIDATION.md#independent-code-and-published-results)). [Start here](START_HERE.md) explains how to read, run and extend the code.

<details>
<summary><b>Run the checks from a fresh clone (Python 3.12, macOS or Linux)</b></summary>

```bash
git clone --depth 1 https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling.git
cd Rb87-D1-clock-EIT-infiber-cooling
python3.12 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python run_checks.py 01      # the checks of chapter 1, about 10 s
.venv/bin/python run_checks.py         # every check, from 20 min to an hour
```

</details>

[Approximations](docs/APPROXIMATIONS.md) · [Modulators](docs/MODULATORS.md) · [Optics](docs/OPTICS.md) · [Limitations](docs/LIMITATIONS.md) · [Thermometry](docs/THERMOMETRY.md) · [Applications](docs/APPLICATIONS.md) · [Reproduction](docs/REPRODUCTION.md) · [Index](docs/INDEX.md)

## Related work

- [Rubidium 5S → 6S two-photon spectroscopy](https://github.com/MichelangeloDondi/Rb-5S-6S-analysis): I proposed, built and ran this experiment during a six-month visit to the unit of Professor Síle Nic Chormaic at OIST in 2025. Its analysis fits all the spectra jointly and plans with simulations how new measurements can improve and extend the results.
- [Twinfit](https://github.com/MichelangeloDondi/twinfit): I developed a Python package that automates joint fitting, residual diagnostics and tests of proposed physical corrections. It grew out of the difficulty of separating broadening mechanisms in rubidium spectra.

## Citation

- M. Dondi, *A design for EIT cooling of ⁸⁷Rb to the axial ground state in a hollow-core fiber*, version 2.6.0 (2026), https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling.

[`CITATION.cff`](CITATION.cff) gives the same reference, and [`CHANGELOG.md`](CHANGELOG.md) lists the contents of each [release](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/releases).

## Author

**Michelangelo Dondi.** Cooling, control and spectroscopy of atomic clouds through light-shift distributions. PhD candidate in AMO physics at the University of Bologna (project [CRYST³](https://www.cryst3.com)). Incoming research fellow at the University of Florence (project [TICTOCGRAV](https://cordis.europa.eu/project/id/772126)).

michelangelo.dondi@unibo.it · [ORCID 0009-0006-9050-2881](https://orcid.org/0009-0006-9050-2881) · [Teaching materials](https://github.com/MichelangeloDondi/Geometria_dal_piano_allo_spazio) · [Research profile](https://github.com/MichelangeloDondi)

In Bologna I co-developed the all-fiber 780 nm laser of a new rubidium apparatus and observed its first magneto-optical trap. I designed and built a 1064 nm optical conveyor belt to carry the atoms into a hollow-core fiber. This repository was developed with the assistance of Claude Code and ChatGPT for coding, documentation and workflow support. The model, the analysis and the scientific decisions are my own.

## Acknowledgments

I thank Francesco Minardi and Marco Prevedelli for the supervision of my PhD and for scientific discussions. The experiment is part of CRYST³, which has received funding from the European Union's Horizon 2020 research and innovation programme under grant agreement No 964531. I thank our CRYST³ partners in Bordeaux for the loan of a fiber electro-optic modulator.

## License

MIT ([`LICENSE`](LICENSE)).
