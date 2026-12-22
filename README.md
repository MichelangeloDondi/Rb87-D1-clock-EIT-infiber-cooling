# A design for EIT cooling of ⁸⁷Rb to the axial ground state in a hollow-core fiber

[![tests](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/actions/workflows/tests.yml/badge.svg)](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/actions/workflows/tests.yml) [![release](https://img.shields.io/github/v/release/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling)](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/releases) ![Python 3.12](https://img.shields.io/badge/python-3.12-blue) [![license: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

I designed and built a 1064 nm optical conveyor belt to transport ⁸⁷Rb atoms into a hollow-core fiber. We have trapped atoms above the fiber tip and are testing transport into the core. I designed a scheme to cool these atoms inside the fiber by electromagnetically induced transparency (EIT). The model grows from a three-level atom to every sublevel of the D1 and D2 lines, in a cloud that moves through the core. It diagonalizes their hyperfine, Zeeman and lattice Stark terms together.

The study leads to three designs.

- **The design to build now cools on the D2 line**, the line of our 780 nm lasers. One laser, one electro-optic modulator (EOM) and one acousto-optic modulator (AOM) make all its light. [Quantum trajectories](chapters/13_second_drive/README.md) of the trapped cloud predict a mean axial occupation **⟨n⟩ = <!--v:design_now-->(3.9 ± 0.1) × 10⁻²<!--/v--> after 10 ms** of cooling. An error of a gauss in the field along the fiber changes ⟨n⟩ by at most <!--v:design_field-->8<!--/v--> percent.
- **The D1 line is the model system.** Its excited level has only two hyperfine levels, which gives the simplest level schemes. [Chapters 1 to 10](#chapters) develop the cooling there, from a three-level atom to the moving cloud.
- **The long-term design cools on the D1 line**, which reaches the lowest ⟨n⟩. Light at 780 nm drives the thermometry and, as a pump, relaxes the demand on the field. With this pump the cloud reaches ⟨n⟩ = <!--v:design_later-->(2.1 ± 0.1) × 10⁻²<!--/v--> at 3.23 G ([chapter 12](chapters/12_pump_laser/README.md)). The design needs a further laser at 795 nm.

<!-- begin designs -->
| | Design to build now | Model system | Long-term design |
|---|---|---|---|
| Cooling light | D2 line, one laser at 780 nm | D1 line, one laser at 795 nm | D1 line, one laser at 795 nm |
| Light that empties \|1,0⟩ | second radio-frequency tone on the EOM | none | a laser at 780 nm |
| Magnetic field along the fiber | 3.23 G, to about a gauss | 55 mG, to some ten milligauss | 3.23 G, to about a gauss |
| ⟨n⟩ after 10 ms | (3.87 ± 0.13) × 10⁻² | (1.75 ± 0.04) × 10⁻² | (2.10 ± 0.09) × 10⁻² |
| Atoms of the start trapped in n = 0 | 93 percent | 97 percent | 96 percent |
| Modulators | EOM near 7.0 GHz with two tones, AOM near 99 MHz | EOM near 7.8 GHz with one tone, AOM near 478 MHz | EOM near 7.8 GHz with one tone, AOM near 478 MHz |
| Where to read it | [chapters 11](chapters/11_d2_line/README.md) and [13](chapters/13_second_drive/README.md) | [chapters 1 to 10](#chapters) | [chapter 12](chapters/12_pump_laser/README.md) |
<!-- end designs -->

*The three designs in the moving cloud. Each cloud starts at 200/30 µK (radial/axial) with its atoms in |1,−1⟩. ⟨n⟩ is the mean over the atoms still trapped, with its standard error. The light is taken as purely circular ([main assumptions](#main-assumptions)).*

Raman sideband spectroscopy with 780 nm light can test these predictions inside the fiber ([sideband thermometry](docs/THERMOMETRY.md)). Its pulse reads only the atoms in |1,−1⟩, which are colder than the others. For the D2 design it gives <!--v:th_clouds_now-->0.7<!--/v--> times the ⟨n⟩ of all the atoms. With an ideal count, <!--v:th_atoms_now-->2.6 × 10³<!--/v--> atoms in |1,−1⟩ per point of the spectrum give ⟨n⟩ with a statistical uncertainty of ±<!--v:th_precision-->20<!--/v--> percent.

The next measurements are the transport of the atoms into the core and their number and temperature there ([experimental steps](docs/APPLICATIONS.md#experimental-steps)). The prediction rests mainly on this temperature and on the polarization, mode profiles and back-reflection of the cooling light ([main assumptions](#main-assumptions)). [Residual heating](#residual-heating) lists what would raise ⟨n⟩ above this value, each source with a remedy and its cost.

![EIT cooling of ⁸⁷Rb atoms in the fiber lattice](images/concept.png)

*__Fig. 1. EIT cooling of ⁸⁷Rb atoms in the fiber lattice.__ (a) The control (+z, σ⁻) and the probe (−z, σ⁺) along the fiber and the field B. The atoms sit in many sites of the lattice, at different distances r from the fiber axis (dash-dotted). A site may hold several atoms, which the model treats as independent. The drawing is not to scale. The two beams couple the clock states |F = 1, m_F = −1⟩ and |F = 2, m_F = +1⟩ to a common excited state. (b) The excitation spectrum of a weak probe on the clock Λ system at the optimum of chapter <!--v:concept_chapter-->7<!--/v-->, on a logarithmic scale. It includes the paths of the probe through |2′,0⟩ and |1′,0⟩. The other tones enter only through their light shifts and the rate at which they empty |2,+1⟩. The second Λ system is not drawn ([Fig. 7.6](chapters/07_f1_interference/README.md#the-two-paths-of-each-λ-system)). The transition n = 1 → 0 samples the spectrum at +<!--v:concept_sideband-->299<!--/v--> kHz and cools. Its reverse samples it at −<!--v:concept_sideband-->299<!--/v--> kHz and heats. The dots give S/S₀ there and at the carrier. The unit S₀ = Ω_p²/Γ is the resonant scattering rate of the probe transition alone at weak drive. The red sideband is excited <!--v:concept_ratio-->834<!--/v--> times more strongly than the blue one. A three-level atom would be exactly dark at the two-photon resonance. The path through F′ = 1 and the emptying of |2,+1⟩ lift the lowest value to <!--v:concept_low-->4.8 × 10⁻⁵<!--/v--> S₀ at <!--v:concept_low_kHz-->+5.1<!--/v--> kHz. (c) ⟨n⟩ of the moving cloud against time for the three designs of the table.*

## Apparatus

The atoms are cooled in a magneto-optical trap (Fig. 4) and an optical molasses, then trapped in the 1064 nm lattice above the fiber tip (Figs. 2b and 3). The magneto-optical trap and the molasses use light at 780 nm from the all-fiber laser system that I co-developed ([Marchesini et al. 2024](https://doi.org/10.1364/OPTCON.525738)). The molasses cools the atoms to about <!--v:T_mol-->4<!--/v--> µK. I operate this apparatus. I built the microscope that images the fiber face, with which I align the coupling of the light into the fiber (Figs. 2d and 5).

![The path of the cooling light and the loading of the atoms](images/setup.png)

*__Fig. 2. The path of the cooling light and the loading of the atoms.__ (a) The optics I designed for the D2 line. One 780 nm laser and an EOM with two drives make the control, the F = 1 repumper and the pump. The light that the AOM returns makes the F = 2 repumper and the probe, and it ends at the optical isolator. The width of each line is proportional to the logarithm of its power. I take a coupling of 70 percent at each entry into the hollow core and 85 percent at each pass of the AOM, so that half of the forward light returns to the atoms. The drawing is not to scale ([details](docs/MODULATORS.md#the-path-of-the-cooling-light)). (b) The molasses and the lattice beams above the fiber tip, drawn to scale ([details](docs/APPARATUS.md#optical-lattice-and-atom-loading)). The inset shows the lattice 0.5 mm above the tip and its depth along the axis. Its scale bar of 10 µm is horizontal. (c) The computed spectrum of the light at the atoms, over an assumed detector noise. (d) The fiber face.*

![⁸⁷Rb atoms trapped in the 1064 nm lattice above the fiber tip](images/apparatus/atoms_in_lattice_40ms.png)

*__Fig. 3. ⁸⁷Rb atoms trapped in the 1064 nm lattice above the fiber tip.__ The atoms form the bright column along the lattice beams 40 ms after their loading, with the background subtracted. One camera pixel spans about 11 µm at the atoms on both axes. The axis x runs from the peak of the profile across the column and z from the bottom edge of the frame ([drawing](tools/lattice_image.py)). Image courtesy of L. Razzai and F. Nasoni, University of Bologna.*

![The magneto-optical trap through a viewport of the vacuum chamber](images/apparatus/mot_chamber_viewport.jpg)

*__Fig. 4. The magneto-optical trap, through a viewport of the vacuum chamber.__ The thin straight line is a resonant 780 nm beam focused on the trap. It marked the axis on which the photodiode that monitors the trap and its collection lens were aligned.*

![The fiber face, under my microscope and a second camera](images/apparatus/fiber_face.png)

*__Fig. 5. The fiber face.__ (a) Guided 1064 nm light in the test fiber of Fig. 6 under my microscope. (b) The core under a second camera ([processing](docs/APPARATUS.md#independent-imaging-of-the-test-fiber)). (c) The core in LED light under my microscope ([dimensions](docs/APPARATUS.md#the-guided-mode)).*

The fiber in the vacuum chamber is about 1.5 m long. I designed and characterized the coupling at both of its ends and aligned it under a horizontal microscope of about 40× magnification, with the transmitted power read in real time. Its transmission at 1064 nm first exceeded 50 percent and fell to about 20 percent within six months. This measurement includes the coupling at both ends, so it does not locate the loss ([guided mode](docs/APPARATUS.md#the-guided-mode)). In a 50 cm test fiber outside vacuum I reached 96 to 97 percent transmission of the light coupled into it, with the laser set to 6.5 W (Figs. 6 and 7). With the laser at 10 W the transmission was slightly lower (Figs. 8 and 9). These are the output powers set on the laser. The power in the fiber was much lower, so that the camera did not saturate without neutral-density filters after the fiber.

![The guided 1064 nm light, against a Gaussian and a rounded hexagonal mode, with the residuals of both fits](images/apparatus/profiles/6.5W__20_3d.png)

*__Fig. 6. The guided 1064 nm light at 96 to 97 percent transmission, against a Gaussian and a flat-topped hexagonal mode with rounded corners.__ The photograph (a to c), the two fits (d and e) and their residuals (f and g) ([details](docs/APPARATUS.md#transverse-intensity-profile)).*

<details>
<summary><b>The guided light along six cuts, and with the laser at 10 W (Figs. 7 to 9)</b></summary>

![The profile of the guided light along six cuts, with the laser at 6.5 W](images/apparatus/profiles/6.5W__20.png)

*__Fig. 7. The guided light along six cuts, with the laser at 6.5 W.__ (a) The fitted hexagons and the cuts. (b to i) The residuals and the intensity along each cut.*

![The guided light with the laser at 10 W, in three dimensions](images/apparatus/profiles/10W__3_3d.png)

*__Fig. 8. The guided light with the laser at 10 W, against a Gaussian and a flat-topped hexagonal mode with rounded corners.__ As Fig. 6.*

![The profile of the guided light along six cuts, with the laser at 10 W](images/apparatus/profiles/10W__3.png)

*__Fig. 9. The guided light along six cuts, with the laser at 10 W.__ As Fig. 7.*

</details>

## Predicted axial occupation and survival

**The D2 line, the design to build now.** Near zero field three atoms in four collect in |1,0⟩ on this line, and the second tone on the EOM returns them to the clock pair. The moving cloud then reaches ⟨n⟩ = <!--v:design_now-->(3.9 ± 0.1) × 10⁻²<!--/v--> at 3.23 G, and <!--v:design_ground-->93 percent<!--/v--> of the atoms of the start end trapped in n = 0 ([chapter 13](chapters/13_second_drive/README.md)). Without a pump the cloud reaches <!--v:d2_cloud-->(6.3 ± 0.1) × 10⁻²<!--/v--> <!--v:d2_cloud_field-->at high field<!--/v--> ([chapter 11](chapters/11_d2_line/README.md)). One laser at 780 nm, an EOM near 7.0 GHz and an AOM near 100 MHz make all the light. The D1 line needs an AOM near 480 MHz. A stray field across the fiber must be canceled to about a tenth of a gauss ([tolerance](chapters/13_second_drive/README.md#tolerance-to-the-field)).

**The D1 line, the model system.** One atom on the fiber axis cools from ⟨n⟩ = <!--v:concept_nstart-->1.68<!--/v--> to <!--v:concept_n10-->5.2 × 10⁻³<!--/v--> in 10 ms, and <!--v:concept_clock-->83<!--/v--> percent of its population ends in the clock pair ([chapter <!--v:concept_chapter-->7<!--/v-->](chapters/07_f1_interference/README.md)). For a thermal cloud at 200/30 µK the trajectories give <!--v:c10_n10-->1.8 × 10⁻²<!--/v--> (<!--v:cloud_factor-->3.4<!--/v--> times that of one atom on the axis) ([chapter 10](chapters/10_trajectories/README.md)). The calculation follows the atoms on bound radial orbits inside the radial cut, <!--v:c9_kept-->51.7<!--/v--> percent of the thermal distribution. Of these atoms <!--v:c10_trapped-->97.9<!--/v--> percent stay trapped, and <!--v:c10_clock-->86<!--/v--> percent of those end in the clock pair ([which atoms](docs/LIMITATIONS.md#cloud-selection-in-chapters-8-to-10)). The standard error of ⟨n⟩ is <!--v:c10_sem-->2<!--/v--> percent, and tests of the numerical parameters change it by at most <!--v:c10_change_max-->1.7<!--/v--> percent ([validation](chapters/10_trajectories/VALIDATION.md#numerical-parameters)).

**The D1 line with 780 nm light, the long-term design.** Without a pump the D1 line cools best only where the field is held to some ten milligauss. A pump laser at 780 nm moves the cooling to 3.23 G, where the cloud still reaches <!--v:design_later-->(2.1 ± 0.1) × 10⁻²<!--/v--> and an error of a gauss costs little ([chapter 12](chapters/12_pump_laser/README.md#the-magnetic-field)). The second tone on the EOM makes the same pump without a further laser, with ⟨n⟩ = <!--v:conf_tone_d1-->(2.2 ± 0.1) × 10⁻²<!--/v--> ([chapter 13](chapters/13_second_drive/README.md)). That is <!--v:conf_ratio-->1.8<!--/v--> times below the D2 line with the same optics.

### Eight configurations of one apparatus

<details>
<summary><b>Both lines without a pump and with each of the two pumps</b></summary>

Chapters 11 to 13 follow the moving cloud on both lines, without a pump near zero field or at high field and with a pump at the clock field. The settings are searched for each, and the second tone keeps those of the laser.

<!-- begin configurations -->
| Line and field | Pump of \|1,0⟩ | ⟨n⟩ after 10 ms | atoms lost | trapped in n = 0 | AOM drive | beyond one laser, one EOM and one AOM |
|---|---|---|---|---|---|---|
| D1, 55 mG | none | (1.7 ± 0.1) × 10⁻² | 2.0 percent | 96.6 percent | 478 MHz | a field held to some ten milligauss |
| D1, 47.5 G | none | (3.1 ± 0.1) × 10⁻² | 5.9 percent | 92.1 percent | 363 MHz | coils for tens of gauss |
| D1, 3.2 G | pump laser at 795 nm | (2.2 ± 0.1) × 10⁻² | 2.8 percent | 95.6 percent | 478 MHz | a second laser with its lock, coils for a few gauss |
| D1, 3.2 G | second tone on the EOM | (2.2 ± 0.1) × 10⁻² | 3.0 percent | 95.4 percent | 478 MHz | a synthesizer and a combiner, coils for a few gauss |
| D2, 144 mG | none | (7.4 ± 0.1) × 10⁻² | 4.7 percent | 89.5 percent | 113 MHz | a field held to some ten milligauss |
| D2, 29.7 G | none | (6.3 ± 0.1) × 10⁻² | 5.2 percent | 90.2 percent | 99 MHz | coils for tens of gauss |
| D2, 3.2 G | pump laser at 780 nm | (3.3 ± 0.1) × 10⁻² | 3.2 percent | 94.0 percent | 99 MHz | a second laser with its lock, coils for a few gauss |
| D2, 3.2 G | second tone on the EOM | (3.9 ± 0.1) × 10⁻² | 3.4 percent | 93.4 percent | 99 MHz | a synthesizer and a combiner, coils for a few gauss |
<!-- end configurations -->

*⟨n⟩ is the mean over the atoms still trapped, with its standard error. The atoms lost are those that leave the trap in the 10 ms of cooling, and those trapped in n = 0 are counted over the atoms of the start. Every cloud starts at 200/30 µK with its atoms in |1,−1⟩. The first row follows the settings of chapter 10 again, with a fifth of its trajectories.*

</details>

EIT cooling has brought trapped ions and neutral atoms in free-space standing waves near the motional ground state. It has also cooled atoms in optical lattices ([Sect. T.1](theory/two_level_atom.md#t1-motivation)). Inside a hollow-core fiber the measured benchmark is ⟨n⟩ = 0.25, reached by Raman sideband cooling of ⁸⁵Rb ([experiment](docs/APPLICATIONS.md#comparison-with-measured-raman-sideband-cooling)). This design proposes EIT cooling of the axial motion inside the fiber ([design choices](docs/DESIGN.md#cooling-scheme)). Our group is also studying radial cooling with the control beam in the LP11 and LP21 modes of the fiber. One challenge is the radial trap frequency. It is much lower than the axial one, so the Lamb–Dicke regime is much harder to reach.

## Residual heating

The D1 line shows the sources of heat one by one, and the D2 line adds the neighbors of F′ = 2 to them ([chapter 11](chapters/11_d2_line/README.md#single-levels-and-the-tensor-light-shift)). At the optimum of chapter <!--v:concept_chapter-->7<!--/v--> one atom on the axis of the D1 line reaches a stationary ⟨n⟩ of <!--v:heat_nss-->4.5 × 10⁻³<!--/v-->. The probe and the control lie Δ/2π = <!--v:heat_delta-->45.4<!--/v--> MHz above their transitions to F′ = 2. A three-level atom at this detuning has the EIT limit (Γ/4Δ)² = <!--v:heat_floor-->1.0 × 10⁻³<!--/v-->, where Γ is the natural linewidth of 5P₁/₂ ([Sect. T.11](theory/cooling_rates.md#t11-cooling-condition-and-cooling-limit)). The table lists what raises ⟨n⟩ above this limit, with the remedy and the cost of each.

| source | in the model | remedy and its cost |
|---|---|---|
| **Second Λ system** | After 10 ms <!--v:heat_out-->17<!--/v--> percent of the atoms are outside the clock pair, <!--v:heat_second-->15<!--/v--> percent in the second Λ system of \|1,0⟩ and \|2,+2⟩. In the stationary state these are <!--v:heat_out_ss-->13<!--/v--> and <!--v:heat_second_ss-->12<!--/v--> percent, so a longer cooling does not empty \|1,0⟩ ([Fig. 7.4](chapters/07_f1_interference/README.md#cooling-from-each-initial-temperature)). The second Λ system also cools the atoms it holds. Weighted by the populations after 10 ms, it gives 36 percent of the red-sideband rate, 49 percent of the blue-sideband rate and 86 percent of the carrier rate ([chapter 7](chapters/07_f1_interference/README.md#the-two-paths-of-each-λ-system)) | A σ⁻ pump on F = 1 → F′ = 1 empties \|1,0⟩ and \|1,+1⟩ and leaves \|1,−1⟩ dark. A second radio-frequency tone on the electro-optic modulator (EOM) makes this pump. On the axis it lowers ⟨n⟩ after 10 ms by a factor of <!--v:op_gain_present-->3.0<!--/v--> ([optics](docs/OPTICS.md#cooling-at-each-optimum)). It needs a purer polarization than the other tones ([optics](docs/OPTICS.md#polarization-purity-at-10-db)). In the moving cloud it changes ⟨n⟩ near zero field by only <!--v:pump_laser_zero_d1_change-->−7 ± 5<!--/v--> percent. Its use there is another. With the pump from an additional laser at 780 nm the cloud reaches <!--v:pump_laser_clock_d1-->(2.1 ± 0.1) × 10⁻²<!--/v--> at the clock field, where an error of 1 G along the fiber costs little ([chapter 12](chapters/12_pump_laser/README.md#the-magnetic-field)). A second tone on the EOM does the same without another laser, with ⟨n⟩ = <!--v:pump_tone_clock_d1-->(2.2 ± 0.1) × 10⁻²<!--/v--> ([chapter 13](chapters/13_second_drive/README.md)). At <!--v:hf_B-->+30.0 G<!--/v--> the cooling light itself repumps these atoms, and \|1,0⟩ holds <!--v:hf_10-->0.38<!--/v--> percent after 10 ms. ⟨n⟩ after 10 ms is then <!--v:hf_factor-->1.58<!--/v--> times that of the optimum near zero field. There the second Λ system no longer cools, and each repumping cycle scatters photons that heat ([Sect. T.23](theory/magnetic_field.md#t23-the-optimum-at-high-field), [design](docs/DESIGN.md#two-field-configurations)) |
| **Scattering of the dark state** | The main component of the dark state is \|1,−1⟩, which the tones excite at 53 s⁻¹. Of this rate 28 s⁻¹ comes from the sideband that the EOM adds above the control, the F = 1 repumper, which repumps nothing at the optimum ([chapter 7](chapters/07_f1_interference/README.md#clock-state-light-shifts-and-scattering)) | In the present scheme this tone cannot be removed ([design](docs/DESIGN.md#sign-of-the-acousto-optic-frequency-shift)). Separating the probe and the control before the fiber removes it, at the cost of a second laser for the F = 2 repumper. On the axis these split optics lower ⟨n⟩ after 10 ms by <!--v:op_split_gain-->6.5<!--/v--> percent ([optics](docs/OPTICS.md#cooling-at-each-optimum), [planned](docs/planned/24_separated_probe_control.md)) |
| **Path through F′ = 1** | No superposition of the clock states is dark on the paths through both F′ = 1 and F′ = 2 ([Sect. T.26](theory/four_paths.md#t26-no-exact-dark-state)). At the tones of the optimum of chapter 6 this path raises ⟨n⟩ after 10 ms from 5.0 × 10⁻³ to 5.4 × 10⁻³ ([chapter 7](chapters/07_f1_interference/README.md#parameter-tolerances-and-comparison-with-chapter-6)) | Only the detuning acts on it, through the weight Δ/(Δ + ω′_hfs) with ω′_hfs/2π = 817 MHz between F′ = 1 and F′ = 2. This weight grows with Δ while the EIT limit (Γ/4Δ)² falls. Their balance with the cooling rate keeps the optimal Δ/2π at tens of megahertz |
| **Field noise** | The field moves the two-photon resonance of the second Λ system by 1.40 kHz/mG against that of the clock pair. With the tones held, a quasi-static noise of <!--v:noise_axial-->25<!--/v--> mG rms along the fiber doubles ⟨n⟩ on the axis ([chapter 7](chapters/07_f1_interference/README.md#magnetic-field-robustness)). An error of 20 mG changes ⟨n⟩ of the moving cloud by at most <!--v:cloud_held-->12<!--/v--> percent ([chapter 11](chapters/11_d2_line/README.md#tolerance-to-the-field)) | A magnetic shield, a pump on \|1,0⟩ and \|1,+1⟩ at the clock field ([chapter 12](chapters/12_pump_laser/README.md)), or the optimum at high field. For one atom on the axis the high field gives the lower ⟨n⟩ above about <!--v:hf_cross-->12 mG rms in each of the three directions<!--/v--> ([measurements](docs/MEASUREMENT.md#low-field-and-high-field-operating-points)) |
| **Light across the core** | In the thermal cloud of chapter 10 ⟨n⟩ after 10 ms is <!--v:cloud_factor-->3.4<!--/v--> times that on the axis. The cloud differs from the axis in its start, its motion and the light across the core ([chapter 10](chapters/10_trajectories/README.md)) | Two or three tones on the acousto-optic modulator (AOM), a synthesizer channel each ([planned](docs/planned/37_two_aom_tones.md)). Flat beam profiles, a shaped and stable launch each ([planned](docs/planned/20_flat_one_beam.md)) |
| **Tones tied to one laser** | One beam and its back-reflection carry the four tones. Their frequencies and powers follow from the EOM, the AOM and the fraction R of the power that returns. Every optimum of the D1 line from chapter 4 on sits at the bound R = 0.5 ([Fig. 11](#optimal-settings-through-the-chapters)). R has not been measured in the apparatus. [A planned chapter](docs/planned/18_back_reflection.md) maps the cooling against R and frees it from the bound | A probe and a control separated before the fiber free their powers and detunings, each configuration at its own cost ([design](docs/DESIGN.md#back-reflection-and-the-acousto-optic-frequency-shift)) |
| **Not yet modeled** | The anti-trapped excited state, the interference of the decay channels, the coherent paths of the further lines of the EOM and the scattering of the lattice light ([planned](docs/planned/README.md)). Added as incoherent tones, the further lines of the EOM change ⟨n⟩ on the axis by <!--v:op_tol_orders-->less than 0.05<!--/v--> percent ([optics](docs/OPTICS.md#tolerances)). Lattice intensity noise at −115 dB/Hz near twice the axial trap frequency adds about 1.5 quanta per second ([limitations](docs/LIMITATIONS.md#effects-omitted-from-the-cooling-models)) | Each enters in its planned chapter. The noise needs an intensity stabilization quiet near that frequency |

## Main assumptions

Three assumptions about the light inside the fiber carry most of the predictions ([limitations](docs/LIMITATIONS.md#main-assumptions)).

| assumption | what depends on it | test or relaxation |
|---|---|---|
| **Polarization purity.** The probe and the control are purely σ⁺ and σ⁻ about the axial field. The two lattice beams are linearly polarized and parallel | A share of the opposite circular polarization in the probe drives \|1,−1⟩ → \|2′,−2⟩ out of the dark state. A circular share of the lattice light adds a vector light shift, which acts on the ground sublevels as a magnetic field along the axis, <!--v:vector_mG-->1.7<!--/v--> mG for a Stokes parameter S₃/S₀ = 0.01. Lattice polarizations that are not parallel also reduce the interference contrast of the lattice. The [Raman thermometry](docs/THERMOMETRY.md) drives its transition through the vector part of the two-photon coupling, which depends on the polarizations of its beams | On the axis an extinction ratio of 10 dB in every tone raises ⟨n⟩ after 10 ms by a factor of <!--v:op_ext_present-->3.0<!--/v-->, and by <!--v:op_ext_present_pump-->18<!--/v--> with the pump. With the pump it then reaches <!--v:op_ext_n_pp-->3.2 × 10⁻²<!--/v-->, above the <!--v:op_ext_n_present-->1.5 × 10⁻²<!--/v--> without it ([optics](docs/OPTICS.md#polarization-purity-at-10-db)). [The planned chapter on elliptical polarization](docs/planned/23_elliptical_polarization.md) adds the coherence of the two polarizations, which this estimate omits |
| **Mode profiles.** Every beam has the LP₀₁ profile J₀² with a 1/e² radius of 19 µm, centered on the axis | The Rabi frequencies across the core, and with them the EIT cooling and the Raman thermometry away from the axis. The two lattice beams interfere with full contrast, which sets the depth and the axial trap frequency of each site. Higher-order modes in either lattice beam would change the depth and the contrast from site to site | Images of the test fiber are fitted with a Gaussian and with a flat-topped hexagon (Figs. 6 to 9). The planned chapters on the [measured mode](docs/planned/19_measured_mode.md) and on [flat profiles](docs/planned/20_flat_one_beam.md) take other profiles. The spread of the [axial trap frequencies](docs/MEASUREMENT.md) in the Raman sideband spectrum tests the profile |
| **Back-reflection.** The backward beam returns the fraction R = 0.5 of the forward power, an assumed upper bound of the double pass through the AOM | Every optimum from chapter 4 on, through the powers of the backward tones. R is the product of the two diffraction efficiencies of the double pass, the other transmissions and the coupling back into the core. With lossless optics elsewhere each pass must diffract about 71 percent ([design](docs/DESIGN.md#back-reflection-and-the-acousto-optic-frequency-shift)) | The split optics need no back-reflection. On the axis they reach ⟨n⟩ = <!--v:op_split_n10-->4.8 × 10⁻³<!--/v--> after 10 ms, <!--v:op_split_gain-->6.5<!--/v--> percent below the present optics ([optics](docs/OPTICS.md#cooling-at-each-optimum)). With half of the returned light ⟨n⟩ of the moving clouds rises by <!--v:R25_range-->14 to 59<!--/v--> percent at the same other settings ([limitations](docs/LIMITATIONS.md#the-mode-radius-the-lattice-and-the-start)). [A planned chapter](docs/planned/18_back_reflection.md) searches them again at each R |

The initial temperature of 200/30 µK is a default until the temperature after the transport is measured. In the moving clouds half or twice these temperatures change ⟨n⟩ by up to <!--v:all_start-->68<!--/v--> percent. At half the temperatures <!--v:lost_cold-->0.2 to 1.3<!--/v--> percent of the atoms are lost, and at twice the temperatures <!--v:lost_hot-->7.4 to 11.2<!--/v--> percent ([limitations](docs/LIMITATIONS.md#the-mode-radius-the-lattice-and-the-start)). The planned chapter [Initial temperature of the cloud](docs/planned/17_initial_temperature.md) maps the cooling against it.

## Chapters

The theory and <!--v:done_count-->thirteen<!--/v--> chapters (<!--v:done_range-->1 to 13<!--/v-->) are done. <!--v:next_part-->Part V<!--/v--> is next, and the parts after it vary the apparatus and the scheme. The tables give ⟨n⟩ after 10 ms from 200/30 µK and 1 − P₀ (the population outside the axial ground level) at each optimum ([details](docs/CHAPTERS.md)).

<!-- begin chapters -->
### Part I. EIT cooling of one atom on the fiber axis

*From the closed forms of a three-level atom to the sixteen D1 sublevels driven by the tones of one laser, in the field and the lattice light. Chapters 3 to 5 treat the second Λ system incoherently. At the zero field of chapters 3 and 4 it is resonant with the first, and chapter 6 treats it coherently.*

| | chapter | ⟨n⟩ after 10 ms | 1 − P₀ | initial temperatures |
|--:|:--|--:|--:|:--|
|  | [Theory](theory/README.md) |  |  |  |
| 1 | [Three-level model](chapters/01_three_level/README.md) | 1.0 × 10⁻⁴ | 7.7 × 10⁻⁵ | 100/15, 200/30, 400/60 µK |
| 2 | [Lattice-site motion](chapters/02_lattice_motion/README.md) | 8.3 × 10⁻⁴ | 5.6 × 10⁻⁴ | 100/15, 200/30, 400/60 µK |
| 3 | [D1 manifold](chapters/03_d1_manifold/README.md) | 1.7 × 10⁻³ | 1.3 × 10⁻³ | 100/15, 200/30, 400/60 µK |
| 4 | [Single-laser tone generation](chapters/04_eom_aom/README.md) | 3.3 × 10⁻² | 2.2 × 10⁻² | 100/15, 200/30, 400/60 µK |
| 5 | [Zeeman and Stark shifts](chapters/05_stark_zeeman/README.md) | 2.5 × 10⁻² | 1.8 × 10⁻² | 100/15, 200/30, 400/60 µK |

### Part II. Dark states and the magnetic field

*From chapter 6, the magnetic field along the fiber becomes a setting of the search. Chapter 6 treats the second Λ system coherently, and chapter 7 adds the paths through F′ = 1.*

| | chapter | ⟨n⟩ after 10 ms | 1 − P₀ | initial temperatures |
|--:|:--|--:|--:|:--|
| 6 | [Second dark resonance](chapters/06_second_dark_state/README.md) | 5.0 × 10⁻³ | 4.5 × 10⁻³ | 100/15, 200/30, 400/60 µK |
| 7 | [F′ = 1 interference](chapters/07_f1_interference/README.md) | 5.2 × 10⁻³ | 4.7 × 10⁻³ | 100/15, 200/30, 400/60 µK |

### Part III. A thermal cloud in the core

*From chapter 8, the atoms spread across the core. There the lattice is shallower and the cooling light weaker.*

| | chapter | ⟨n⟩ after 10 ms | 1 − P₀ | initial temperatures |
|--:|:--|--:|--:|:--|
| 8 | [Frozen three-dimensional cloud](chapters/08_cloud/README.md) | 1.0 × 10⁻¹ | 7.1 × 10⁻² | 200/30 µK |
| 9 | [Radial motion](chapters/09_radial_motion/README.md) | 2.9 × 10⁻² | 2.1 × 10⁻² | 200/30 µK |
| 10 | [Quantum trajectories](chapters/10_trajectories/README.md) | 1.8 × 10⁻² | 1.5 × 10⁻² | 200/30 µK |

### Part IV. The D2 line and optical pumping

*The same four tones on the D2 line, compared with the D1 line on the axis and in the moving cloud. Further light then empties |1,0⟩ and |1,+1⟩ into the clock pair. The values are those of the moving cloud, on the D2 line for chapters 11 and 13 and on the D1 line with the pump laser for chapter 12.*

| | chapter | ⟨n⟩ after 10 ms | 1 − P₀ | initial temperatures |
|--:|:--|--:|--:|:--|
| 11 | [The D2 line](chapters/11_d2_line/README.md) | (6.3 ± 0.1) × 10⁻² | 4.9 × 10⁻² | 200/30 µK |
| 12 | [Optical pumping with an additional laser](chapters/12_pump_laser/README.md) | (2.1 ± 0.1) × 10⁻² | 1.7 × 10⁻² | 200/30 µK |
| 13 | [Optical pumping by a second tone on the EOM](chapters/13_second_drive/README.md) | (3.9 ± 0.1) × 10⁻² | 3.3 × 10⁻² | 200/30 µK |
<!-- end chapters -->

![⟨n⟩ after 10 ms through the chapters](images/headline.png)

*__Fig. 10. Axial occupation before and after reoptimization.__ ⟨n⟩ at the optimum of each chapter (filled circles) and at the previous optimum evaluated in the current model (open squares).*

### Optimal settings through the chapters

The settings move with each refinement (Fig. 11). Once the second dark resonance enters in chapter 6, the optimal field leaves the clock field of <!--v:clock_field3-->3.229<!--/v--> G that chapter 5 holds. It moves to <!--v:track_B_low-->52<!--/v--> to <!--v:track_B_high-->59<!--/v--> mG along the axis. This shifts the two-photon resonance of the second Λ system. Its narrow resonance then lies on the red sideband, like that of the clock pair. The back-reflection reaches its upper bound R = <!--v:R_max-->0.5<!--/v--> in every chapter that optimizes it (chapters <!--v:track_R-->4 to 9<!--/v-->). Chapter 10 holds it there together with the acousto-optic frequency shift. A lower initial temperature moves the optimum to a larger detuning and a weaker probe in every chapter where it is computed. The optimum at high field keeps nearly the detuning and the Rabi frequencies of the optimum near zero field. It moves the frequencies of the two modulators.

![The optimal settings from chapter to chapter](images/tracking.png)

*__Fig. 11. The optimal settings from chapter to chapter.__ Circles joined by a line give the optimum of each chapter from 200/30 µK. Triangles pointing down and up give those from 100/15 and 400/60 µK, joined by dotted and dash-dotted lines. Diamonds joined by a dashed line give the optimum at high field. Chapters 8 to 10 are optimized from 200/30 µK only. (a) The detuning of the control. (b) The Rabi frequencies of the control and the probe. (c) The two-photon detunings of the tones and between the light-shifted clock states. (d) The magnetic field along the fiber axis. (e) The frequency and (f) the index of the electro-optic modulator. (g) The forward power at the atoms. (h) The shift f_A of the acousto-optic modulator. The backward beam passes it twice in the order −1. Its drive frequency −f_A/2 is on the right axis. Open markers are settings a chapter holds: the field of chapters 3 to 5 and the acousto-optic frequency shift of chapter 10. The back-reflection is at its bound in every chapter from 4 on and is not drawn.*

<details>
<summary><b>Planned extensions (Parts V to VIII)</b></summary>

<!-- begin roadmap -->
### Part V. Additional coupling mechanisms

*From the end of Part IV, the reference design. Each chapter adds one effect that the model still omits, from the interference of the decay channels to the scattering of the lattice light.*

| | chapter |
|--:|:--|
| 14 | [Interference of the decay channels](docs/planned/14_decay_interference.md) |
| 15 | [The other sidebands of the EOM](docs/planned/15_modulator_sidebands.md) |
| 16 | [Photon scattering from the lattice](docs/planned/16_lattice_scattering.md) |

### Part VI. Engineering the light and the trap

*In the cloud ⟨n⟩ after 10 ms is 3.4 times that of one atom on the axis. The two differ in their start, their motion and their settings. The profile of the light matters at fixed settings. At the optimum of chapter 8 an atom at rest 10.9 µm off the axis reaches ⟨n⟩ = 0.026 after 10 ms. With the light of the axis there it reaches 0.17. The first two chapters vary the initial temperature of the cloud and the back-reflection of the cooling light, which no measurement fixes yet. Each later variant changes one element of the apparatus, first the light and then the trap. The measured mode and the flat profiles form a chain, and the other variants branch from Part IV.*

| | chapter |
|--:|:--|
| 17 | [Initial temperature of the cloud](docs/planned/17_initial_temperature.md) |
| 18 | [Back-reflection of the cooling light](docs/planned/18_back_reflection.md) |
| 19 | [The measured guided mode](docs/planned/19_measured_mode.md) |
| 20 | [Flat profile of one cooling beam](docs/planned/20_flat_one_beam.md) |
| 21 | [Flat profiles of both cooling beams](docs/planned/21_flat_both_beams.md) |
| 22 | [Flat lattice](docs/planned/22_flat_lattice.md) |
| 23 | [Elliptical polarization](docs/planned/23_elliptical_polarization.md) |
| 24 | [Probe and control separated before the fiber](docs/planned/24_separated_probe_control.md) |
| 25 | [Fiber with a 10 µm mode](docs/planned/25_fiber_10um.md) |
| 26 | [Lattice power](docs/planned/26_lattice_power.md) |
| 27 | [Lattice in the LP02 mode](docs/planned/27_lattice_lp02.md) |
| 28 | [Shorter lattice wavelength](docs/planned/28_shorter_lattice_wavelength.md) |

### Part VII. Alternative cooling schemes and subsequent manipulation

*Starting from Part IV, each scheme is optimized with its own settings in the same apparatus and compared with the clock scheme. Delta-kick cooling then narrows the axial momentum of the atoms released along the fiber.*

| | chapter |
|--:|:--|
| 29 | [Transverse stretched Λ system](docs/planned/29_transverse_stretched.md) |
| 30 | [Stretched states and swapped roles](docs/planned/30_stretched_swapped.md) |
| 31 | [Double EIT in a tripod and a quadrupod](docs/planned/31_double_eit.md) |
| 32 | [Raman and degenerate Raman sideband cooling](docs/planned/32_raman_sideband.md) |
| 33 | [⁸⁵Rb on the D1 line](docs/planned/33_rb85.md) |
| 34 | [Cesium on the D1 line](docs/planned/34_cs.md) |
| 35 | [Delta-kick cooling](docs/planned/35_delta_kick.md) |
| 36 | [Comparison with free space and with other fiber experiments](docs/planned/36_comparisons.md) |

### Part VIII. Refinements of the reference design

*From chapter 10. Two or three tones on the acousto-optic modulator may bring the cloud closer to one atom on the axis. The excited state, which the lattice repels, moves in its own potential.*

| | chapter |
|--:|:--|
| 37 | [Two tones on the AOM](docs/planned/37_two_aom_tones.md) |
| 38 | [Anti-trapped excited state](docs/planned/38_anti_trapped_excited_state.md) |
<!-- end roadmap -->

</details>

## Design choices

<details>
<summary><b>Seven design parameters and their physical basis</b></summary>

| Design parameter | Physical basis |
|---|---|
| [Cooling scheme](docs/DESIGN.md#cooling-scheme) | EIT cooling is continuous. On the axis its resonance is wider than the anharmonic shift per quantum. |
| [Transition](docs/DESIGN.md#transition) | The D1 line has two excited hyperfine levels separated by 817 MHz. The D2 line has four. |
| [Isotope](docs/DESIGN.md#isotope) | The ground-state hyperfine splitting is 6.8 GHz in ⁸⁷Rb and 3.0 GHz in ⁸⁵Rb. The larger splitting reduces off-resonant coupling to the other ground manifold. |
| [Lattice wavelength](docs/DESIGN.md#lattice-wavelength) | At 1064 nm the two clock states have nearly equal lattice light shifts. |
| [Ground states](docs/DESIGN.md#ground-states) | The clock transition shifts by 2.8 Hz/mG near zero field. The stretched-state alternatives shift by 1.40 or 2.10 kHz/mG. |
| [Magnetic field direction](docs/DESIGN.md#magnetic-field-direction) | An axial field allows the transverse guided fields to drive σ⁺ or σ⁻ transitions in the ideal polarization limit. |
| [Frequency generation](docs/DESIGN.md#back-reflection-and-the-acousto-optic-frequency-shift) | One laser and two modulators produce four phase-coherent tones and additional [sidebands](docs/DESIGN.md#sidebands-of-the-electro-optic-modulator) that the model omits. The design also considers separating the probe and the control before the fiber, without the back-reflection. |

</details>

## Reproduction and tests

Every chapter stores its results, and [`run_checks.py`](run_checks.py) checks that the code still gives them and that every page and figure shows them. The checks of chapters 1 to 9 recompute ⟨n⟩ at the stored optimum, and a page whose numbers differ from the results fails. The same checks run on GitHub at every push to the main branch, where the whole suite takes from about 20 min to an hour, depending on the load of the runners.

Each chapter has a validation page ([list](docs/INDEX.md)) that compares its model with a limit, an independent method or a refined computation. In chapter 1 the master equation reproduces the closed forms of the cooling rate and the cooling limit deep in the Lamb–Dicke regime, at a tenth of the real η ([Fig. V1.1](chapters/01_three_level/VALIDATION.md#closed-forms-versus-master-equation)). Independent code, written from scratch, returns the stationary ⟨n⟩ of chapters 1 and [6](chapters/06_second_dark_state/VALIDATION.md#independent-code). It also reproduces the simulation with which EIT cooling was proposed and the cooling time of the first experiment ([Table V1.1](chapters/01_three_level/VALIDATION.md#independent-code-and-published-results)). In chapter 10 the trajectories of atoms at rest reproduce the master equation ([Fig. V10.1](chapters/10_trajectories/VALIDATION.md#atoms-at-rest)).

[`START_HERE.md`](START_HERE.md) explains how to read, run and extend the code. It changes [one setting](START_HERE.md#parameter-changes-and-regression-tests) and shows the check that fails, and it gives the steps that [add a chapter](START_HERE.md#extension-of-the-study). `run_checks.py 01` runs the checks of chapter 1 alone in about 10 s. The theory recomputes with its figures and checks in one to two minutes, and [Reproduction](docs/REPRODUCTION.md) gives the time and memory of every chapter. The checks run on macOS, Linux and Windows from a clone or from a ZIP archive. From a fresh clone with Python 3.12 on macOS or Linux:

```bash
git clone https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling.git
cd Rb87-D1-clock-EIT-infiber-cooling
python3.12 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python run_checks.py
```

[Approximations](docs/APPROXIMATIONS.md) · [Modulators](docs/MODULATORS.md) · [Optics](docs/OPTICS.md) · [Limitations](docs/LIMITATIONS.md) · [Thermometry](docs/THERMOMETRY.md) · [Applications](docs/APPLICATIONS.md) · [Reproduction](docs/REPRODUCTION.md) · [Index](docs/INDEX.md)

## Related work

- [Rubidium 5S → 6S two-photon spectroscopy](https://github.com/MichelangeloDondi/Rb-5S-6S-analysis): I proposed, built and ran this experiment during a six-month visit to the unit of Professor Síle Nic Chormaic at OIST in 2025. Its analysis fits all the spectra jointly and plans with simulations how new measurements can improve and extend the results.
- [Twinfit](https://github.com/MichelangeloDondi/twinfit): I developed a Python package that automates joint fitting, residual diagnostics and tests of proposed physical corrections. It grew out of the difficulty of separating broadening mechanisms in rubidium spectra.

## Citation

- M. Dondi, *A design for EIT cooling of ⁸⁷Rb to the axial ground state in a hollow-core fiber*, version 1.0.0 (2026), https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling.

[`CITATION.cff`](CITATION.cff) gives the same reference, and [`CHANGELOG.md`](CHANGELOG.md) lists the contents of each [release](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/releases).

## Author

**Michelangelo Dondi.** Cooling, control and spectroscopy of atomic clouds through light-shift distributions. PhD candidate in AMO physics at the University of Bologna (project [CRYST³](https://www.cryst3.com)). Incoming research fellow at the University of Florence (project [TICTOCGRAV](https://cordis.europa.eu/project/id/772126)).

michelangelo.dondi@unibo.it · [ORCID 0009-0006-9050-2881](https://orcid.org/0009-0006-9050-2881) · [Teaching materials](https://github.com/MichelangeloDondi/Geometria_dal_piano_allo_spazio) · [Research profile](https://github.com/MichelangeloDondi)

In Bologna I co-developed the all-fiber 780 nm laser of a new rubidium apparatus and observed its first magneto-optical trap. I designed and built a 1064 nm optical conveyor belt to carry the atoms into a hollow-core fiber. This repository was developed with the assistance of Claude Code and ChatGPT for coding, documentation and workflow support. The model, the analysis and the scientific decisions are my own.

## Acknowledgments

I thank Francesco Minardi and Marco Prevedelli for the supervision of my PhD and for scientific discussions. I thank Valeria Pioli, who began under my supervision a first study of EIT cooling without most constraints of the fiber ([EIT_cooling_simulation](https://github.com/valepioli/EIT_cooling_simulation)). The experiment is part of CRYST³, which has received funding from the European Union's Horizon 2020 research and innovation programme under grant agreement No 964531. I thank our CRYST³ partners in Bordeaux for the loan of a fiber electro-optic modulator.

## License

MIT ([`LICENSE`](LICENSE)).
