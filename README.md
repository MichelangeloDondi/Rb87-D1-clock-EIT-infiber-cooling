# A design for EIT cooling of ⁸⁷Rb to the axial ground state in a hollow-core fiber

[![tests](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/actions/workflows/tests.yml/badge.svg)](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/actions/workflows/tests.yml) [![release](https://img.shields.io/github/v/release/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling)](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/releases) ![Python 3.12](https://img.shields.io/badge/python-3.12-blue) [![license: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

I designed and built a 1064 nm optical conveyor belt to transport ⁸⁷Rb atoms into a hollow-core fiber. We have trapped atoms above the fiber tip and are testing transport into the core. I designed a scheme to cool these atoms inside the fiber by electromagnetically induced transparency (EIT). The model grows from a three-level atom to every sublevel of the D1 and D2 lines, in a cloud that moves through the core. It diagonalizes their hyperfine, Zeeman and lattice Stark terms together.

![EIT cooling of ⁸⁷Rb atoms in the fiber lattice](images/concept.png)

*__Fig. 1. EIT cooling of ⁸⁷Rb atoms in the fiber lattice.__ (a) The control (+z, σ⁻) and the probe (−z, σ⁺) run along the fiber and the magnetic field B. The atoms sit in many sites of the lattice, at different distances r from the fiber axis (dash-dotted). The drawing is not to scale. (b) The computed excitation spectrum of the probe on the clock states |1,−1⟩ and |2,+1⟩, for one atom on the axis at the optimum of chapter <!--v:concept_chapter-->7<!--/v-->. The transition n = 1 → 0 samples it at +<!--v:concept_sideband-->299<!--/v--> kHz and cools. Its reverse samples it at −<!--v:concept_sideband-->299<!--/v--> kHz and heats. The first is excited <!--v:concept_ratio-->834<!--/v--> times more strongly. The unit S₀ = Ω_p²/Γ is the resonant scattering rate of the probe alone at weak drive. The path through F′ = 1 and the emptying of |2,+1⟩ keep the lowest value at <!--v:concept_low-->4.8 × 10⁻⁵<!--/v--> S₀, at <!--v:concept_low_kHz-->+5.1<!--/v--> kHz ([the two Λ systems](chapters/07_f1_interference/README.md#the-two-paths-of-each-λ-system)). (c) ⟨n⟩ of the moving cloud against time for the three designs of Fig. 2.*

The design to build now cools on the D2 line, the line of our 780 nm lasers (Fig. 2a). One laser, one electro-optic modulator (EOM) and one acousto-optic modulator (AOM) make all its light. [Quantum trajectories](chapters/13_second_drive/README.md) of the trapped cloud predict a mean axial occupation **⟨n⟩ = <!--v:design_now-->(3.9 ± 0.1) × 10⁻²<!--/v--> after 10 ms** of cooling. An error of a gauss in the field along the fiber changes ⟨n⟩ by at most <!--v:design_field-->8<!--/v--> percent. The calculation takes pure circular polarizations. With one percent of the power in the opposite one, an extinction ratio of 20 dB, ⟨n⟩ rises by <!--v:pol_design_20-->28 percent<!--/v--> at the best settings ([chapter 14](chapters/14_polarization/README.md)).

The D1 line is the model system (Fig. 2b). Its excited level has only two hyperfine levels, which gives the simplest level schemes, and [chapters 1 to 10](#chapters) develop the cooling there. It also reaches the lowest ⟨n⟩, so that the long-term design cools on this line (Fig. 2c). Light at 780 nm then drives the thermometry and pumps |1,0⟩, which relaxes the demand on the field. With this pump the cloud reaches ⟨n⟩ = <!--v:design_later-->(2.1 ± 0.1) × 10⁻²<!--/v--> at 3.23 G ([chapter 12](chapters/12_pump_laser/README.md)). The design needs a further laser at 795 nm.

![The three designs and their tolerance to the magnetic field](images/designs.png)

*__Fig. 2. Three designs.__ (a) The design to build now. An EOM with two drives adds the F = 1 repumper and the pump to the control. The light that the AOM returns carries the F = 2 repumper and the probe. (b) The model system, with one drive on the EOM and no pump. (c) The long-term design, with the pump from a laser at 780 nm. The AOM frequencies are those of its drive at each optimum. (d) ⟨n⟩ of the moving cloud against the error of the field along the fiber, with every tone held.*

EIT cooling has brought trapped ions and neutral atoms in free-space standing waves near the motional ground state. It has also cooled atoms in optical lattices ([Sect. T.1](theory/two_level_atom.md#t1-motivation)). Inside a hollow-core fiber the measured benchmark is ⟨n⟩ = 0.25, reached by Raman sideband cooling of ⁸⁵Rb ([experiment](docs/APPLICATIONS.md#comparison-with-measured-raman-sideband-cooling)). This design proposes EIT cooling of the axial motion inside the fiber. Our group is also studying radial cooling with the control beam in the LP11 and LP21 modes of the fiber. One challenge is the radial trap frequency. It is much lower than the axial one, so the Lamb–Dicke regime is much harder to reach.

## Apparatus

The atoms are cooled in a magneto-optical trap and an optical molasses, then trapped in the 1064 nm lattice above the fiber tip (Figs. 3 to 5). The trap and the molasses use light at 780 nm from the all-fiber laser system that I co-developed ([Marchesini et al. 2024](https://doi.org/10.1364/OPTCON.525738)). The molasses cools the atoms to about <!--v:T_mol-->4<!--/v--> µK. I operate this apparatus. I built the microscope that images the fiber face, with which I align the coupling of the light into the fiber (Figs. 3d and 6).

![The path of the cooling light and the loading of the atoms](images/setup.png)

*__Fig. 3. The path of the cooling light and the loading of the atoms.__ (a) The optics I designed for the D2 line. One 780 nm laser and an EOM with two drives make the control, the F = 1 repumper and the pump. The light that the AOM returns makes the F = 2 repumper and the probe, and it ends at the optical isolator. The width of each line is proportional to the logarithm of its power. I take a coupling of 70 percent at each entry into the hollow core and 85 percent at each pass of the AOM, so that half of the forward light returns to the atoms. The 1064 nm lattice beams lose the same 30 percent at their entry on each side, drawn on a scale of their own. The drawing is not to scale ([details](docs/MODULATORS.md#the-path-of-the-cooling-light)). (b) The molasses and the lattice beams above the fiber tip, drawn to scale ([details](docs/APPARATUS.md#optical-lattice-and-atom-loading)). The inset shows the lattice 0.5 mm above the tip and its depth along the axis. Its scale bar of 10 µm is horizontal. (c) The computed spectrum of the light at the atoms, over an assumed detector noise. (d) The fiber face.*

![⁸⁷Rb atoms trapped in the 1064 nm lattice above the fiber tip](images/apparatus/atoms_in_lattice_40ms.png)

*__Fig. 4. ⁸⁷Rb atoms trapped in the 1064 nm lattice above the fiber tip.__ The atoms form the bright column along the lattice beams 40 ms after their loading, with the background subtracted. One camera pixel spans about 11 µm at the atoms on both axes. The axis x runs from the peak of the profile across the column and z from the bottom edge of the frame ([drawing](tools/lattice_image.py)). Image courtesy of L. Razzai and F. Nasoni, University of Bologna.*

![The magneto-optical trap through a viewport of the vacuum chamber](images/apparatus/mot_chamber_viewport.jpg)

*__Fig. 5. The magneto-optical trap, through a viewport of the vacuum chamber.__ The thin straight line is a resonant 780 nm beam focused on the trap. It marked the axis on which the photodiode that monitors the trap and its collection lens were aligned.*

![The fiber face, under my microscope and a second camera](images/apparatus/fiber_face.png)

*__Fig. 6. The fiber face.__ (a) Guided 1064 nm light in the test fiber of Fig. 7 under my microscope. (b) The core under a second camera ([processing](docs/APPARATUS.md#independent-imaging-of-the-test-fiber)). (c) The core in LED light under my microscope ([dimensions](docs/APPARATUS.md#the-guided-mode)).*

The fiber in the vacuum chamber is about 1.5 m long. I designed and characterized the coupling at both of its ends and aligned it under a horizontal microscope of about 40× magnification, with the transmitted power read in real time. Its transmission at 1064 nm first exceeded 50 percent and fell to about 20 percent within six months. This measurement includes the coupling at both ends, so it does not locate the loss ([guided mode](docs/APPARATUS.md#the-guided-mode)). In a 50 cm test fiber outside vacuum I reached 96 to 97 percent transmission of the light coupled into it, with the laser set to 6.5 W (Figs. 7 and 8). With the laser at 10 W the transmission was slightly lower (Figs. 9 and 10). These are the output powers set on the laser. The power in the fiber was much lower, so that the camera did not saturate without neutral-density filters after the fiber.

![The guided 1064 nm light, against a Gaussian and a rounded hexagonal mode, with the residuals of both fits](images/apparatus/profiles/6.5W__20_3d.png)

*__Fig. 7. The guided 1064 nm light at 96 to 97 percent transmission, against a Gaussian and a flat-topped hexagonal mode with rounded corners.__ The photograph (a to c), the two fits (d and e) and their residuals (f and g) ([details](docs/APPARATUS.md#transverse-intensity-profile)).*

<details>
<summary><b>The guided light along six cuts, and with the laser at 10 W (Figs. 8 to 10)</b></summary>

![The profile of the guided light along six cuts, with the laser at 6.5 W](images/apparatus/profiles/6.5W__20.png)

*__Fig. 8. The guided light along six cuts, with the laser at 6.5 W.__ (a) The fitted hexagons and the cuts. (b to i) The residuals and the intensity along each cut.*

![The guided light with the laser at 10 W, in three dimensions](images/apparatus/profiles/10W__3_3d.png)

*__Fig. 9. The guided light with the laser at 10 W, against a Gaussian and a flat-topped hexagonal mode with rounded corners.__ As Fig. 7.*

![The profile of the guided light along six cuts, with the laser at 10 W](images/apparatus/profiles/10W__3.png)

*__Fig. 10. The guided light along six cuts, with the laser at 10 W.__ As Fig. 8.*

</details>

## Predicted axial occupation and survival

Chapters 11 to 13 follow the moving cloud on both lines, without a pump and with each of two pumps (Fig. 11). On the D2 line near zero field <!--v:d2_zero-->37<!--/v--> percent of the atoms end in |1,0⟩. The second tone on the EOM returns them to the clock pair at 3.23 G, and <!--v:design_ground-->93 percent<!--/v--> of the atoms of the start then end trapped in n = 0 ([chapter 13](chapters/13_second_drive/README.md)). Without a pump the cloud reaches ⟨n⟩ = <!--v:d2_cloud-->(6.0 ± 0.1) × 10⁻²<!--/v--> <!--v:d2_cloud_field-->near zero field<!--/v--> ([chapter 11](chapters/11_d2_line/README.md)). On the D1 line the same optics with the second tone reach <!--v:conf_tone_d1-->(2.2 ± 0.1) × 10⁻²<!--/v-->, which is <!--v:conf_ratio-->1.8<!--/v--> times lower. A stray field across the fiber must be canceled to about a tenth of a gauss ([tolerance](chapters/13_second_drive/README.md#tolerance-to-the-field)).

![The mean axial occupation and the survival of eight predicted clouds](images/clouds.png)

*__Fig. 11. The predicted clouds after 10 ms of cooling.__ (a) ⟨n⟩ of all the atoms still trapped, with its standard error, ⟨n⟩ of those in |1,−1⟩ and the value that a Raman pulse on them reads. (b) The share of the atoms of the start that end trapped in the axial ground level. Every cloud starts at 200/30 µK (radial/axial) with its atoms in |1,−1⟩. The settings are searched for each cloud, and the second tone keeps those of the pump laser.*

Raman sideband spectroscopy with 780 nm light can test these predictions inside the fiber ([chapter 15](chapters/15_raman_thermometry/README.md)). Its pulse reads only the atoms in |1,−1⟩. For the D2 design it gives <!--v:th_clouds_now-->0.7<!--/v--> times the ⟨n⟩ of all the atoms. With an ideal count, <!--v:th_atoms_now-->2.6 × 10³<!--/v--> atoms in |1,−1⟩ per point of the spectrum give ⟨n⟩ with a statistical uncertainty of ±<!--v:th_precision-->20<!--/v--> percent. The next measurements are the transport of the atoms into the core and their number and temperature there ([experimental steps](docs/APPLICATIONS.md#experimental-steps)).

The calculation follows the atoms on bound radial orbits inside the radial cut, <!--v:c9_kept-->51.7<!--/v--> percent of the thermal distribution ([which atoms](docs/LIMITATIONS.md#cloud-selection-in-chapters-8-to-10)). The trap of chapter 10 keeps <!--v:c10_trapped-->97.9<!--/v--> percent of these atoms during the cooling. The standard error of ⟨n⟩ is <!--v:c10_sem-->2<!--/v--> percent there, and <!--v:c10_clock-->86<!--/v--> percent of the trapped atoms end in the clock pair. Tests of the numerical parameters change it by at most <!--v:c10_change_max-->1.7<!--/v--> percent ([validation](chapters/10_trajectories/VALIDATION.md#numerical-parameters)).

## Residual heating

One atom on the axis of the D1 line cools from ⟨n⟩ = <!--v:concept_nstart-->1.68<!--/v--> to <!--v:concept_n10-->5.2 × 10⁻³<!--/v--> in 10 ms and reaches a stationary <!--v:heat_nss-->4.5 × 10⁻³<!--/v--> ([chapter 7](chapters/07_f1_interference/README.md)). A three-level atom at the same detuning of <!--v:heat_delta-->45.4<!--/v--> MHz has the EIT limit (Γ/4Δ)² = <!--v:heat_floor-->1.0 × 10⁻³<!--/v--> ([Sect. T.11](theory/cooling_rates.md#t11-cooling-condition-and-cooling-limit)). Fig. 12 shows what raises ⟨n⟩ and what removes each source.

![By how much each source of residual heat raises the mean axial occupation, and what removes it](images/limits.png)

*__Fig. 12. What raises ⟨n⟩ and what removes it.__ Each bar gives the factor of one source on ⟨n⟩ after 10 ms, for one atom on the axis of the fiber. The second bar compares the moving cloud of chapter 10 with this atom. The brown bar compares the D2 line with the D1 line near zero field. The factors depend on the settings and do not multiply.*

Each remedy has a cost. A second laser at 795 nm or 780 nm needs its own lock, and a second tone on the EOM needs a synthesizer and light with an extinction ratio of about 20 dB. Two tones on the AOM need a synthesizer channel each, and flat beam profiles a shaped and stable launch. A probe separated from the control before the fiber needs another laser for the F = 2 repumper. [Limitations](docs/LIMITATIONS.md#sources-of-residual-heating) describes each source and the effects that the model still omits.

## Main assumptions

Several properties of the loaded fiber are not yet measured. Fig. 13 changes each of them in turn. The returned power weighs most on the design to build now. With half of it ⟨n⟩ rises by <!--v:tone_R25_d2-->59<!--/v--> percent.

The model system asks for the purest light. An extinction ratio of 20 dB in every tone raises its ⟨n⟩ by <!--v:pol_rise_d1_20-->a factor of 3.3<!--/v-->. For the design to build now the rise is <!--v:pol_rise_d2_tone_20-->42 percent<!--/v--> at the same settings ([chapter 14](chapters/14_polarization/README.md)). The atoms can measure this ratio inside the fiber ([measurements](docs/MEASUREMENT.md#polarization-purity)).

![The change of the mean axial occupation when one assumption on the apparatus or on the start changes](images/assumptions.png)

*__Fig. 13. The weight of each assumption.__ ⟨n⟩ of the moving cloud between 7 and 10 ms, over its value for the design, when one assumption changes. (a) The design to build now. (b) The model system. The tones are set again on the light shifts of each case, as a calibration in the laboratory would. The numbers at the right give the atoms lost in the 10 ms of cooling ([details](docs/LIMITATIONS.md#the-mode-radius-the-lattice-and-the-start)).*

Every beam has the profile of the fundamental mode, centered on the axis. Images of the test fiber are fitted with a Gaussian and with a flat-topped hexagon (Figs. 7 to 10). [Limitations](docs/LIMITATIONS.md#main-assumptions) gives what depends on each assumption and how to test it.

## Chapters

The theory and <!--v:done_count-->fifteen<!--/v--> chapters are done. Each chapter adds one effect to the model and optimizes the settings again (Fig. 14). [Optima of the chapters](docs/CHAPTERS.md) shows how ⟨n⟩ and the settings move from one to the next.

![The chapters, with a drawing of what each one adds and the mean axial occupation at its optimum](images/chapters.png)

*__Fig. 14. The chapters.__ What each one adds to the model, and ⟨n⟩ after 10 ms at its optimum from 200/30 µK. The arrows follow the order of the chapters.*

<!-- begin chapters -->
**Part I. EIT cooling of one atom on the fiber axis.** From the closed forms of a three-level atom to the sixteen D1 sublevels driven by the tones of one laser.

[Theory](theory/README.md) · [1. Three-level model](chapters/01_three_level/README.md) · [2. Lattice-site motion](chapters/02_lattice_motion/README.md) · [3. D1 manifold](chapters/03_d1_manifold/README.md) · [4. Single-laser tone generation](chapters/04_eom_aom/README.md) · [5. Zeeman and Stark shifts](chapters/05_stark_zeeman/README.md)

**Part II. Dark states and the magnetic field.** The field along the fiber becomes a setting of the search. The second Λ system and the paths through F′ = 1 enter coherently.

[6. Second dark resonance](chapters/06_second_dark_state/README.md) · [7. F′ = 1 interference](chapters/07_f1_interference/README.md)

**Part III. A thermal cloud in the core.** The atoms spread across the core, where the lattice is shallower and the cooling light weaker.

[8. Frozen three-dimensional cloud](chapters/08_cloud/README.md) · [9. Radial motion](chapters/09_radial_motion/README.md) · [10. Quantum trajectories](chapters/10_trajectories/README.md)

**Part IV. The D2 line and optical pumping.** The same four tones on the D2 line. Further light then empties |1,0⟩ and |1,+1⟩ into the clock pair, and every polarization becomes slightly elliptical. A Raman pulse reads the clouds of both lines.

[11. The D2 line](chapters/11_d2_line/README.md) · [12. Optical pumping with an additional laser](chapters/12_pump_laser/README.md) · [13. Optical pumping by a second tone on the EOM](chapters/13_second_drive/README.md) · [14. Polarization purity](chapters/14_polarization/README.md) · [15. Raman thermometry](chapters/15_raman_thermometry/README.md)
<!-- end chapters -->

The <!--v:planned_count-->twenty-four<!--/v--> [planned chapters](docs/planned/README.md) add the effects that the model still omits, vary the light and the trap and compare other cooling schemes.

## Design choices

[Design choices](docs/DESIGN.md) gives the physical basis and the alternatives of each part of the scheme:

[Cooling scheme](docs/DESIGN.md#cooling-scheme) · [Transition](docs/DESIGN.md#transition) · [Isotope](docs/DESIGN.md#isotope) · [Lattice wavelength](docs/DESIGN.md#lattice-wavelength) · [Ground states](docs/DESIGN.md#ground-states) · [Direction of the magnetic field](docs/DESIGN.md#magnetic-field-direction) · [Frequency generation](docs/DESIGN.md#back-reflection-and-the-acousto-optic-frequency-shift)

## Reproduction and tests

Every chapter stores its results, and [`run_checks.py`](run_checks.py) checks that the code still gives them and that every page and figure shows them. The same checks run on GitHub at every push to the main branch. Each chapter has a validation page ([list](docs/INDEX.md)) that compares its model with a limit, an independent method or a refined computation. Independent code, written from scratch, returns the stationary ⟨n⟩ of chapters 1 and [6](chapters/06_second_dark_state/VALIDATION.md#independent-code). It also reproduces the simulation with which EIT cooling was proposed and the cooling time of the first experiment ([chapter 1](chapters/01_three_level/VALIDATION.md#independent-code-and-published-results)).

[Start here](START_HERE.md) explains how to read, run and extend the code, and [Reproduction](docs/REPRODUCTION.md) gives the time and memory of every chapter. From a fresh clone with Python 3.12 on macOS or Linux:

```bash
git clone https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling.git
cd Rb87-D1-clock-EIT-infiber-cooling
python3.12 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python run_checks.py 01      # the checks of chapter 1, about 10 s
.venv/bin/python run_checks.py         # every check, from 20 min to an hour
```

[Approximations](docs/APPROXIMATIONS.md) · [Modulators](docs/MODULATORS.md) · [Optics](docs/OPTICS.md) · [Limitations](docs/LIMITATIONS.md) · [Thermometry](docs/THERMOMETRY.md) · [Applications](docs/APPLICATIONS.md) · [Reproduction](docs/REPRODUCTION.md) · [Index](docs/INDEX.md)

## Related work

- [Rubidium 5S → 6S two-photon spectroscopy](https://github.com/MichelangeloDondi/Rb-5S-6S-analysis): I proposed, built and ran this experiment during a six-month visit to the unit of Professor Síle Nic Chormaic at OIST in 2025. Its analysis fits all the spectra jointly and plans with simulations how new measurements can improve and extend the results.
- [Twinfit](https://github.com/MichelangeloDondi/twinfit): I developed a Python package that automates joint fitting, residual diagnostics and tests of proposed physical corrections. It grew out of the difficulty of separating broadening mechanisms in rubidium spectra.

## Citation

- M. Dondi, *A design for EIT cooling of ⁸⁷Rb to the axial ground state in a hollow-core fiber*, version 1.3.0 (2026), https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling.

[`CITATION.cff`](CITATION.cff) gives the same reference, and [`CHANGELOG.md`](CHANGELOG.md) lists the contents of each [release](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/releases).

## Author

**Michelangelo Dondi.** Cooling, control and spectroscopy of atomic clouds through light-shift distributions. PhD candidate in AMO physics at the University of Bologna (project [CRYST³](https://www.cryst3.com)). Incoming research fellow at the University of Florence (project [TICTOCGRAV](https://cordis.europa.eu/project/id/772126)).

michelangelo.dondi@unibo.it · [ORCID 0009-0006-9050-2881](https://orcid.org/0009-0006-9050-2881) · [Teaching materials](https://github.com/MichelangeloDondi/Geometria_dal_piano_allo_spazio) · [Research profile](https://github.com/MichelangeloDondi)

In Bologna I co-developed the all-fiber 780 nm laser of a new rubidium apparatus and observed its first magneto-optical trap. I designed and built a 1064 nm optical conveyor belt to carry the atoms into a hollow-core fiber. This repository was developed with the assistance of Claude Code and ChatGPT for coding, documentation and workflow support. The model, the analysis and the scientific decisions are my own.

## Acknowledgments

I thank Francesco Minardi and Marco Prevedelli for the supervision of my PhD and for scientific discussions. I thank Valeria Pioli, who began under my supervision a first study of EIT cooling without most constraints of the fiber ([EIT_cooling_simulation](https://github.com/valepioli/EIT_cooling_simulation)). The experiment is part of CRYST³, which has received funding from the European Union's Horizon 2020 research and innovation programme under grant agreement No 964531. I thank our CRYST³ partners in Bordeaux for the loan of a fiber electro-optic modulator.

## License

MIT ([`LICENSE`](LICENSE)).
