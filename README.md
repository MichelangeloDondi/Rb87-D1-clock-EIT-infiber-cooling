# Ground-state cooling of atoms in a hollow-core fiber

[![tests](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/actions/workflows/tests.yml/badge.svg)](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/actions/workflows/tests.yml) [![release](https://img.shields.io/github/v/release/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling)](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/releases) ![Python 3.12](https://img.shields.io/badge/python-3.12-blue) [![license: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

I designed and built a 1064 nm optical conveyor belt to transport ⁸⁷Rb atoms into a hollow-core fiber. We have trapped atoms above the fiber tip and are testing transport into the core. I designed a cooling scheme for the atoms inside the fiber using electromagnetically induced transparency (EIT) on the D1 line.

For a cloud initially at 200 µK radially and 30 µK axially, [quantum trajectories](10_trajectories/README.md) predict **⟨n⟩ = <!--v:c10_n10-->1.8 × 10⁻²<!--/v--> after 10 ms** for the atoms that remain trapped. The calculation starts with the <!--v:c9_kept-->51.7<!--/v--> percent of the thermal distribution that the model selects, on bound orbits inside the radial cut. Of those atoms, <!--v:c10_trapped-->97.9<!--/v--> percent stay trapped.

Inside the fiber I model both wavelengths with the same LP₀₁ intensity profile, J₀², with a 1/e² radius of 19 µm. In a test fiber I measured a broad intensity plateau at high transmission (Fig. 6). The spread of the [axial trap frequencies](docs/MEASUREMENT.md) in the [Raman sideband spectrum](docs/THERMOMETRY.md) tests this profile.

![EIT cooling of an atom in a fiber lattice](images/concept.png)

*__Fig. 1. EIT cooling of an atom in the fiber lattice.__ (a) The control (+z, σ⁻) and probe (−z, σ⁺) couple the clock states |F = 1, m_F = −1⟩ and |F = 2, m_F = +1⟩ to a common excited state. (b) The excitation spectrum at the optimum of chapter <!--v:concept_chapter-->7<!--/v-->, with a dark carrier and a narrow peak on the red sideband. (c) ⟨n⟩ there from 200/30 µK (radial/axial) and its stationary value (dashed).*

## Apparatus

The atoms are cooled in a magneto-optical trap (Fig. 4) and a molasses, then trapped in the 1064 nm lattice above the fiber tip (Figs. 2b and 3). The magneto-optical trap and the molasses use light at 780 nm from an all-fiber laser system ([Marchesini et al. 2024](https://doi.org/10.1364/OPTCON.525738)). I operate this apparatus and built the microscope that images the fiber face to align the launch (Figs. 2d and 5).

![The path of the cooling light and the loading of the atoms](images/setup.png)

*__Fig. 2. The path of the cooling light and the loading of the atoms.__ (a) The optics of the four tones ([details](docs/MODULATORS.md#the-path-of-the-cooling-light)). (b) The molasses and the lattice beams above the fiber tip ([details](docs/APPARATUS.md#optical-lattice-and-atom-loading)). The inset shows the lattice 0.5 mm above the tip and its depth along the axis. Its scale bar of 10 µm is horizontal. (c) The spectra of the two beams at the optimum of chapter 7, each order with the Lorentzian profile of an interferometer of 20 MHz resolution. The light band sums these profiles over both beams. (d) The fiber face.*

![⁸⁷Rb atoms trapped in the 1064 nm lattice above the fiber tip](images/apparatus/atoms_in_lattice_40ms.png)

*__Fig. 3. ⁸⁷Rb atoms trapped in the 1064 nm lattice above the fiber tip.__ The atoms form the bright column along the lattice beams 40 ms after their loading, with the background subtracted. Both axes have one scale of about 11 µm per camera pixel at the atoms. x runs across the lattice from the center of the column, and z along it from the bottom of the frame. The frame is cropped to 1.5 mm on each side of the column ([drawing](tools/lattice_image.py)). Image courtesy of L. Razzai and F. Nasoni, University of Bologna.*

<img src="images/apparatus/mot_chamber_viewport.jpg" alt="The magneto-optical trap through a viewport" width="340">

*__Fig. 4. The magneto-optical trap, through a viewport of the vacuum chamber.__ Light scattered on the viewports surrounds the trap, and the large bright spot above it is the back-reflection mirror.*

![The fiber face, under my microscope and a second camera](images/apparatus/fiber_face.png)

*__Fig. 5. The fiber face.__ (a) Guided 1064 nm light in the test fiber of Fig. 6 under my microscope. (b) The core under a second camera ([processing](docs/APPARATUS.md#independent-imaging-of-the-test-fiber)). (c) The core in LED light under my microscope ([dimensions](docs/APPARATUS.md#the-guided-mode)).*

In a 50 cm test fiber outside vacuum I reached 96 to 97 percent transmission at 6.5 W (Figs. 6 to 9). I tuned the mode matching with the power of the fiber laser.

![The guided 1064 nm light, against a Gaussian and a rounded hexagonal mode, with the residuals of both fits](images/apparatus/profiles/6.5W__20_3d.png)

*__Fig. 6. The guided 1064 nm light at 96 to 97 percent transmission, against a Gaussian and a flat-topped hexagonal mode with rounded corners.__ The photograph (a to c), the two fits (d and e) and their residuals (f and g) ([details](docs/APPARATUS.md#transverse-intensity-profile)).*

![The profile of the guided light at 6.5 W along six cuts](images/apparatus/profiles/6.5W__20.png)

*__Fig. 7. The guided light at 6.5 W along six cuts.__ (a) The fitted hexagons and the cuts. (b to i) The residuals and the intensity along each cut.*

![The guided light at 10 W in three dimensions](images/apparatus/profiles/10W__3_3d.png)

*__Fig. 8. The guided light at 10 W, against a Gaussian and a flat-topped hexagonal mode with rounded corners.__ As Fig. 6.*

![The profile of the guided light at 10 W along six cuts](images/apparatus/profiles/10W__3.png)

*__Fig. 9. The guided light at 10 W along six cuts.__ As Fig. 7.*

**Guided intensity profile.** The [loading estimate](docs/APPARATUS.md) uses Gaussian beams outside the fiber. The Gaussian and rounded hexagon in Figs. 6–9 fit images of the test fiber, while the model takes the LP₀₁ profile inside the core. In our group we also study radial cooling with the LP11 and LP21 modes of the fiber.

## Predicted axial occupation and survival

For comparison, Raman sideband cooling of ⁸⁵Rb in a hollow-core fiber reached ⟨n⟩ = 0.25 ([experiment](docs/APPLICATIONS.md#comparison-with-measured-raman-sideband-cooling)).

One atom on the fiber axis cools from ⟨n⟩ = <!--v:concept_nstart-->1.68<!--/v--> to <!--v:concept_n10-->5.2 × 10⁻³<!--/v--> in 10 ms, with <!--v:concept_clock-->83<!--/v--> percent of the atoms in the clock pair ([chapter <!--v:concept_chapter-->7<!--/v-->](07_f1_interference/README.md)). For a thermal cloud at 200/30 µK the trajectory calculation gives <!--v:c10_n10-->1.8 × 10⁻²<!--/v--> (<!--v:cloud_factor-->3.4<!--/v--> times the value for one atom on the axis) ([chapter 10](10_trajectories/README.md)). Its standard error is <!--v:c10_sem-->2<!--/v--> percent. Tests of the time step, the radial grid and the axial levels change it by at most <!--v:c10_change_max-->1.7<!--/v--> percent. Their errors are <!--v:c10_err_low-->1.2<!--/v--> to <!--v:c10_err_high-->2.1<!--/v--> percent ([validation](10_trajectories/VALIDATION.md#numerical-parameters)). Of the trapped atoms, <!--v:c10_clock-->86<!--/v--> percent end in the clock pair ([which atoms](docs/LIMITATIONS.md#cloud-selection-in-chapters-810)).

## Residual heating

At the optimum of chapter <!--v:concept_chapter-->7<!--/v--> one atom on the axis reaches a stationary ⟨n⟩ of <!--v:heat_nss-->4.5 × 10⁻³<!--/v-->. The probe and the control lie Δ/2π = <!--v:heat_delta-->45.4<!--/v--> MHz above their transitions to F′ = 2. A three-level atom at this detuning has the EIT limit (Γ/4Δ)² = <!--v:heat_floor-->1.0 × 10⁻³<!--/v-->, where Γ is the natural linewidth of 5P₁/₂ ([Sect. 0.11](00_theory/README.md#011-cooling-condition-and-cooling-limit)). The table lists what heats beyond it, with the lever and the cost of each.

| source | in the model | lever and its cost |
|---|---|---|
| **Second Λ system** | After 10 ms <!--v:heat_out-->17<!--/v--> percent of the atoms are outside the clock pair, <!--v:heat_second-->15<!--/v--> percent in the second Λ system of \|1,0⟩ and \|2,+2⟩. It gives 36 percent of the rate on the red sideband, 49 percent of that on the blue sideband and 86 percent of that on the carrier ([chapter 7](07_f1_interference/README.md#the-two-paths-of-each-λ-system)) | A σ⁻ pump on F = 1 → F′ = 1 empties \|1,0⟩ and \|1,+1⟩ and leaves \|1,−1⟩ dark. A second radio-frequency tone on the electro-optic modulator (EOM) can make this pump ([planned](planned/13_optical_pumping.md)). At <!--v:hf_B-->+30.0 G<!--/v--> the cooling light returns these atoms, and ⟨n⟩ after 10 ms is <!--v:hf_factor-->1.58<!--/v--> times higher ([design](DESIGN.md#two-field-configurations)) |
| **Scattering of the dark state** | The main component of the dark state is \|1,−1⟩, which the tones excite at 53 s⁻¹. Of this rate 28 s⁻¹ come from the sideband that the EOM adds above the control, a tone that repumps nothing ([chapter 7](07_f1_interference/README.md#clock-state-light-shifts-and-scattering)) | In the present scheme this tone cannot be removed ([design](DESIGN.md#sign-of-the-acousto-optic-frequency-shift)). A probe and a control separated before the fiber remove it, with repumpers made separately ([planned](planned/22_bragg_grating.md)) |
| **Path through F′ = 1** | No superposition of the clock states is dark on the paths through both F′ = 1 and F′ = 2 ([Sect. 0.26](00_theory/README.md#026-no-exact-dark-state)). At the tones of the optimum of chapter 6 this path raises ⟨n⟩ after 10 ms from 5.0 × 10⁻³ to 5.4 × 10⁻³ ([chapter 7](07_f1_interference/README.md#parameter-tolerances-and-comparison-with-chapter-6)) | Only the detuning acts on it, through the weight Δ/(Δ + ω′_hfs) with ω′_hfs/2π = 817 MHz between F′ = 1 and F′ = 2. With the cooling rate this weight holds the optima at Δ/2π of tens of megahertz |
| **Field noise** | The field moves the two-photon resonance of the second Λ system by 1.40 kHz/mG against that of the clock pair. With the tones held, a quasi-static noise of <!--v:noise_axial-->25<!--/v--> mG rms along the fiber doubles ⟨n⟩ ([chapter 7](07_f1_interference/README.md#magnetic-field-robustness)) | A magnetic shield. Or the optimum at high field, better above about <!--v:hf_cross-->12 mG rms in each of the three directions<!--/v--> ([measurements](docs/MEASUREMENT.md#low-field-and-high-field-operating-points)) |
| **Light across the core** | In the thermal cloud of chapter 10 ⟨n⟩ after 10 ms is <!--v:cloud_factor-->3.4<!--/v--> times that on the axis. Most of this is expected to come from the light that varies across the core ([chapter 10](10_trajectories/README.md)) | Two or three tones on the acousto-optic modulator (AOM), a synthesizer channel each ([planned](planned/11_two_aom_tones.md)). Flat beam profiles, a shaped and stable launch each ([planned](planned/18_flat_one_beam.md)) |
| **Tones tied to one laser** | One beam and its back-reflection carry the four tones. Their frequencies and powers follow from the EOM, the AOM and the fraction R of the power that returns. Every optimum from chapter 4 on sits at the bound R = 0.5 ([optima](docs/CHAPTERS.md#optimized-control-parameters)) | A probe and a control separated before the fiber free their powers and detunings, each configuration at its own cost ([design](DESIGN.md#back-reflection-and-the-acousto-optic-frequency-shift)) |
| **Not yet modeled** | The model omits the anti-trapped excited state and the interference of the decay channels. It also omits the other sidebands of the EOM and the scattering of the lattice light ([planned](planned/README.md)). Lattice intensity noise at −115 dB/Hz near twice the axial trap frequency adds about 1.5 quanta per second ([limitations](docs/LIMITATIONS.md#effects-omitted-from-the-cooling-models)) | Each enters in its planned chapter. The noise needs an intensity stabilization quiet near that frequency |

## Chapters

<!--v:done_count-->Eleven<!--/v--> chapters (0 to 10) are done. Part IV is next, and Parts V and VI list variants of the apparatus and of the scheme (<!--v:planned_count-->twenty-two<!--/v--> planned chapters in all). The tables give ⟨n⟩ after 10 ms from 200/30 µK and 1 − P₀ (the population outside the axial ground level) at each optimum ([details](docs/CHAPTERS.md)).

<!-- begin chapters -->
### Part I. EIT cooling of one atom on the fiber axis

*From the closed forms of a three-level atom to the sixteen D1 sublevels driven by the tones of one laser, in the field and the lattice light. Chapters 3 to 5 treat the second Λ system incoherently. At the zero field of chapters 3 and 4 it is resonant with the first, and chapter 6 treats it coherently.*

| | chapter | ⟨n⟩ after 10 ms | 1 − P₀ | initial temperatures |
|--:|:--|--:|--:|:--|
| 0 | [EIT cooling theory](00_theory/README.md) |  |  |  |
| 1 | [Three-level model](01_three_level/README.md) | 1.0 × 10⁻⁴ | 7.7 × 10⁻⁵ | 100/15, 200/30, 400/60 µK |
| 2 | [Lattice-site motion](02_lattice_motion/README.md) | 8.3 × 10⁻⁴ | 5.6 × 10⁻⁴ | 100/15, 200/30, 400/60 µK |
| 3 | [D1 manifold](03_d1_manifold/README.md) | 1.7 × 10⁻³ | 1.3 × 10⁻³ | 100/15, 200/30, 400/60 µK |
| 4 | [Single-laser tone generation](04_eom_aom/README.md) | 3.3 × 10⁻² | 2.2 × 10⁻² | 100/15, 200/30, 400/60 µK |
| 5 | [Zeeman and Stark shifts](05_stark_zeeman/README.md) | 2.5 × 10⁻² | 1.8 × 10⁻² | 100/15, 200/30, 400/60 µK |

### Part II. Dark states and the magnetic field

*From chapter 6, the magnetic field along the fiber becomes a setting of the search. Chapter 6 treats the second Λ system coherently, and chapter 7 adds the paths through F′ = 1.*

| | chapter | ⟨n⟩ after 10 ms | 1 − P₀ | initial temperatures |
|--:|:--|--:|--:|:--|
| 6 | [Second dark resonance](06_second_dark_state/README.md) | 5.0 × 10⁻³ | 4.5 × 10⁻³ | 100/15, 200/30, 400/60 µK |
| 7 | [F′ = 1 interference](07_f1_interference/README.md) | 5.2 × 10⁻³ | 4.7 × 10⁻³ | 100/15, 200/30, 400/60 µK |

### Part III. A thermal cloud in the core

*From chapter 8, the atoms spread across the core. There the lattice is shallower and the cooling light weaker.*

| | chapter | ⟨n⟩ after 10 ms | 1 − P₀ | initial temperatures |
|--:|:--|--:|--:|:--|
| 8 | [Frozen three-dimensional cloud](08_cloud/README.md) | 1.0 × 10⁻¹ | 7.1 × 10⁻² | 200/30 µK |
| 9 | [Radial motion](09_radial_motion/README.md) | 2.9 × 10⁻² | 2.1 × 10⁻² | 200/30 µK |
| 10 | [Quantum trajectories](10_trajectories/README.md) | 1.8 × 10⁻² | 1.5 × 10⁻² | 200/30 µK |
<!-- end chapters -->

![⟨n⟩ after 10 ms through the chapters](images/headline.png)

*__Fig. 10. Axial occupation before and after reoptimization.__ ⟨n⟩ at the optimum of each chapter (filled circles) and at the previous optimum evaluated in the current model (open squares).*

<details>
<summary><b>Planned extensions (Parts IV–VI)</b></summary>

<!-- begin roadmap -->
### Part IV. Two-tone modulation and additional coupling mechanisms

*From chapter 10, the reference design. Two chapters add radio-frequency tones. Two or three tones on the acousto-optic modulator may bring the cloud closer to one atom on the axis. A second tone on the EOM may pump the atoms out of |1,0⟩ and |1,+1⟩ into the clock pair. The other chapters add the effects that the model still omits, from the anti-trapped excited state to the scattering of the lattice light. A last step assembles the model of Part IV from those that change ⟨n⟩.*

| | chapter |
|--:|:--|
| 11 | [Two tones on the AOM](planned/11_two_aom_tones.md) |
| 12 | [Anti-trapped excited state](planned/12_anti_trapped_excited_state.md) |
| 13 | [Optical pumping by a second tone on the EOM](planned/13_optical_pumping.md) |
| 14 | [Interference of the decay channels](planned/14_decay_interference.md) |
| 15 | [The other sidebands of the EOM](planned/15_modulator_sidebands.md) |
| 16 | [Photon scattering from the lattice](planned/16_lattice_scattering.md) |

### Part V. Engineering the light and the trap

*In the cloud ⟨n⟩ after 10 ms is 3.4 times that of one atom on the axis. The two differ in their start, their motion and their settings. The profile of the light matters at fixed settings. At the optimum of chapter 8 an atom at rest 10.9 µm off the axis reaches ⟨n⟩ = 0.026 after 10 ms. With the light of the axis there it reaches 0.17. Each variant changes one element of the apparatus, first the light and then the trap. The measured mode and the flat profiles form a chain, and the other variants branch from Part IV.*

| | chapter |
|--:|:--|
| 17 | [The measured guided mode](planned/17_measured_mode.md) |
| 18 | [Flat profile of one cooling beam](planned/18_flat_one_beam.md) |
| 19 | [Flat profiles of both cooling beams](planned/19_flat_both_beams.md) |
| 20 | [Flat lattice](planned/20_flat_lattice.md) |
| 21 | [Elliptical polarization](planned/21_elliptical_polarization.md) |
| 22 | [Probe and control separated before the fiber](planned/22_bragg_grating.md) |
| 23 | [Fiber with a 10 µm mode](planned/23_fiber_10um.md) |
| 24 | [Lattice of 1 W per beam](planned/24_lattice_1w.md) |
| 25 | [Lattice in the LP02 mode](planned/25_lattice_lp02.md) |
| 26 | [Shorter lattice wavelength](planned/26_shorter_lattice_wavelength.md) |

### Part VI. Alternative cooling schemes and subsequent manipulation

*Starting from Part IV, each scheme is optimized with its own settings in the same apparatus and compared with the clock scheme. Delta-kick cooling then narrows the axial momentum of the atoms released along the fiber.*

| | chapter |
|--:|:--|
| 27 | [Transverse stretched Λ system](planned/27_transverse_stretched.md) |
| 28 | [Stretched states and swapped roles](planned/28_stretched_swapped.md) |
| 29 | [Raman and degenerate Raman sideband cooling](planned/29_raman_sideband.md) |
| 30 | [The D2 line, ⁸⁵Rb and Cs](planned/30_d2_rb85_cs.md) |
| 31 | [Delta-kick cooling](planned/31_delta_kick.md) |
| 32 | [Comparison with free space and with other fiber experiments](planned/32_comparisons.md) |
<!-- end roadmap -->

</details>

## Design choices

| Design parameter | Physical basis |
|---|---|
| [Cooling scheme](DESIGN.md#cooling-scheme) | EIT cooling is continuous. On the axis its resonance is wider than the anharmonic shift per quantum. |
| [Transition](DESIGN.md#transition) | The D1 line has two excited hyperfine levels separated by 817 MHz. The D2 line has four. |
| [Isotope](DESIGN.md#isotope) | The ground-state hyperfine splitting is 6.8 GHz in ⁸⁷Rb and 3.0 GHz in ⁸⁵Rb. The larger splitting reduces off-resonant coupling to the other ground manifold. |
| [Lattice wavelength](DESIGN.md#lattice-wavelength) | At 1064 nm the two clock states have nearly equal lattice light shifts. |
| [Ground states](DESIGN.md#ground-states) | The clock transition shifts by 2.8 Hz/mG near zero field. The stretched-state alternatives shift by 1.40 or 2.10 kHz/mG. |
| [Magnetic field direction](DESIGN.md#magnetic-field-direction) | An axial field allows the transverse guided fields to drive σ⁺ or σ⁻ transitions in the ideal polarization limit. |
| [Frequency generation](DESIGN.md#back-reflection-and-the-acousto-optic-frequency-shift) | One laser and two modulators produce four phase-coherent tones and additional [sidebands](DESIGN.md#sidebands-of-the-electro-optic-modulator) that the model omits. The design also considers separating the probe and the control before the fiber, without the back-reflection. |

## Code and documentation

[`START_HERE.md`](START_HERE.md) explains how to read, run and extend the code. `.venv/bin/python run_checks.py` runs every check. Each chapter has a validation page that compares its model with a limit, an independent route or a refined computation. In chapter 1 the master equation reproduces the closed forms of the cooling rate and the cooling limit ([Fig. V1.1](01_three_level/VALIDATION.md#closed-forms-versus-master-equation)).

[Approximations](docs/APPROXIMATIONS.md) · [Modulators](docs/MODULATORS.md) · [Limitations](docs/LIMITATIONS.md) · [Thermometry](docs/THERMOMETRY.md) · [Applications](docs/APPLICATIONS.md) · [Reproduction](docs/REPRODUCTION.md) · [Index](INDEX.md)

## Citation

Cite the version used through [`CITATION.cff`](CITATION.cff) or the [releases](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/releases), whose contents [`CHANGELOG.md`](CHANGELOG.md) lists.

## About me

**Michelangelo Dondi.** Probing and controlling atoms through light-shift distributions 🔹 PhD candidate in AMO physics @ University of Bologna 🔹 Incoming research fellow @ University of Florence

I study how spatial variations in light intensity affect laser cooling, atomic motion and precision spectroscopy. My PhD with Francesco Minardi and Marco Prevedelli is co-funded by [CRYST³](https://www.unibo.it/en/research/projects-and-initiatives/research-projects-horizon-2020/586/687/8544). Francesco Minardi coordinated this EU Horizon 2020 project on cold atoms in hollow-core fibers. My fellowship in Nicola Poli's group in Florence will be funded by TICTOCGRAV, his ERC Consolidator Grant.

michelangelo.dondi@unibo.it · [ORCID 0009-0006-9050-2881](https://orcid.org/0009-0006-9050-2881) · [Teaching materials](https://github.com/MichelangeloDondi/Geometria_dal_piano_allo_spazio) · [Research profile](https://github.com/MichelangeloDondi)

This repository was developed with the assistance of Claude Code and ChatGPT for coding, documentation and workflow support. The model, the analysis and the scientific decisions are my own.

## Related work

- [Rubidium 5S → 6S spectroscopy](https://github.com/MichelangeloDondi/Rb-5S-6S-analysis): I proposed, built and ran a Doppler-free two-photon experiment at 993 nm at OIST in 2025. Its digital twin designs the next measurement, from beam preparation and frequency calibration to uncertainty forecasts.
- [Twinfit](https://github.com/MichelangeloDondi/twinfit): I developed a Python package that automates joint fitting, residual diagnostics and tests of proposed physical corrections. It grew out of the difficulty of separating broadening mechanisms in rubidium spectra.

## Acknowledgments

I thank Francesco Minardi for the supervision of my PhD and for scientific discussions, and L. Razzai and F. Nasoni for the image of Fig. 3. The experiment is part of CRYST³, which has received funding from the European Union's Horizon 2020 research and innovation programme under grant agreement No 964531. I thank our CRYST³ partners in Bordeaux for the loan of a fiber electro-optic modulator.

## License

MIT ([`LICENSE`](LICENSE)), except the image of Fig. 3.
