# Design choices

The apparatus and the model rest on a few choices that every chapter inherits. This page states each choice and the reason for it.

## Laboratory frame and notation

The fiber axis is z. The forward beam carries the control and travels along +z. The backward beam carries the probe and travels along −z. Sublevels |F, m⟩ and polarizations are both labeled about +z. A field component q = +1 (σ⁺), 0 (π) or −1 (σ⁻) drives the transitions |F, m⟩ → |F′, m + q⟩. The rule holds whatever the direction in which the beam travels. The magnetic field is the signed component B_z along +z. Reversing the field therefore reverses the Zeeman shift of every sublevel and leaves the transitions that each beam drives unchanged.

Frequencies are quoted as ν = ω/2π, with the symbols of the table. A detuning is the frequency of the tone minus that of its transition at the atom, so that Δ > 0 lies to the blue.

| Quantity | Quoted as |
|---|---|
| Rabi frequency | Ω/2π |
| Detuning | Δ/2π |
| Light shift of the narrow resonance | δ₊/2π |
| Width | γ/2π |

## Cooling scheme

Raman sideband cooling of ⁸⁵Rb inside a hollow-core fiber has reached ⟨n⟩ = 0.25 [Leong 2020]. This study designs for the fiber a scheme that, to our knowledge, has not been used there: continuous cooling by electromagnetically induced transparency (EIT). The table lists the cooling reported inside hollow-core fibers, beside EIT cooling in a free-space lattice and near an optical nanofiber.

| Motion and method | Result |
|---|---|
| ⁸⁸Sr in an 813 nm lattice inside a hollow-core fiber, laser cooling | during the transport and by Doppler and sideband cooling on the 689 nm line in the lattice, with no ⟨n⟩ reported [Okaba 2014] |
| Axial motion of ⁸⁵Rb in an 821 nm lattice inside a hollow-core fiber, Raman sideband cooling | ⟨n⟩ from 3.3 to 0.25 in 120 cycles of pulses [Leong 2020] |
| Radial motion, gray molasses with delta-kick cooling | 1.1 µK [Wang 2022] |
| Atoms in a free-space lattice, EIT cooling | a quantum gas formed in less than 10 ms, starting with EIT cooling [Xin 2025] |
| Cs atoms trapped near an optical nanofiber, EIT cooling with free-space or guided light | the storage time in the trap raised from 79 to 400 ms with free-space beams and from 50 to 131 ms with guided light [Pache 2026] |

The radial cooling of [Wang 2022] improved the sensitivity of an atom interferometer inside the fiber by three orders of magnitude.

Both EIT cooling and Raman sideband cooling remove motional quanta through a two-photon transition between two ground sublevels. Both return the atom by spontaneous emission, and both reach the ground state of a tightly confining site. They differ in how selective the transition is. EIT cooling is continuous. Its cooling resonance is the narrow dressed state, tens of kilohertz wide. At the optimum of chapter 7 the resonance is 39 kHz wide. In the lattice site the anharmonic shift of the red sideband is about 2 kHz per quantum (chapter 2). One setting therefore cools every occupied level at once. The rate on the red sideband of level n grows as n. A warm cloud is thus cooled fastest where it is hottest [Morigi 2000, Roos 2000]. Resolved Raman sideband cooling must address the red sideband with a two-photon resonance narrow enough to resolve it [Monroe 1995, Hamann 1998]. Its coupling of level n depends on n. In its pulsed form a pulse therefore transfers one level fully and the others in part. The sequence must be adapted as the cloud cools. Degenerate Raman sideband cooling is continuous. It requires the Zeeman splitting to equal the axial frequency [Vuletić 1998, Kerman 2000]:

```math
|g_F|\mu_B B = \hbar\omega_z.
```

This condition holds at one trap frequency only. The axial frequency of the anharmonic site falls with n, and that of the guided lattice falls across the core.

EIT cooling should therefore be the more robust to the axial temperature of the cloud. One setting serves many axial temperatures. The optimum of chapter 7 was found at 200/30 µK. For an atom on the axis that starts from another ⟨n⟩, the table compares this optimum with the optimum found for that start ([chapter 7](../chapters/07_f1_interference/README.md)).

| Initial ⟨n⟩ | ⟨n⟩ after 10 ms, optimum of chapter 7 | ⟨n⟩ after 10 ms, optimum found for this start |
|---|---|---|
| <!--v:transfer_nc-->0.63<!--/v--> | <!--v:transfer_c-->4.8 × 10⁻³<!--/v--> | <!--v:own_c-->4.5 × 10⁻³<!--/v--> |
| <!--v:transfer_nh-->3.97<!--/v--> | <!--v:transfer_h-->6.3 × 10⁻³<!--/v--> | <!--v:own_h-->5.5 × 10⁻³<!--/v--> |

The argument is weaker across the core, which a radially warmer cloud explores farther. The cooling resonance of EIT falls with the intensity of the control light faster than the red sideband falls with the depth of the lattice. The light shift δ₊ that places it falls about as the intensity over the detuning. Between the axis and the cut of the cloud, the lattice Stark shift of the excited state raises the detuning from 32 to 61 MHz. The axial frequency ω_z falls as the square root of the depth ([chapter 8](../chapters/08_cloud/README.md#the-dressed-states-across-the-core)). The table compares this resonance with those of Raman sideband cooling.

| Scheme | Cooling resonance set by | Across the core |
|---|---|---|
| EIT cooling | the light shift δ₊ | The resonance follows the red sideband only in part. Its width narrows off the axis as well. |
| Resolved Raman sideband cooling | the laser frequencies | The resonance does not follow the red sideband at all. It can be placed between the axial frequencies of the axis and of the edge. |
| Degenerate Raman sideband cooling | the field | The resonance does not follow the red sideband at all. It can be placed between the axial frequencies of the axis and of the edge. |

Which scheme cools a radially warm cloud better is therefore a quantitative question, which the planned chapter on Raman sideband cooling answers for the same cloud.

Two or three radio-frequency tones on the AOM would widen the region of the core that cools nearly as the axis does. In the double pass each passage diffracts on either tone. Two drive frequencies thus give three backward components, each with its probe and its F = 2 repumper at another two-photon detuning. Each probe is resonant with the red sideband at another radius. The components beat at the difference of the drive frequencies and its double. The beat modulates the backward beam in time and uniformly along the fiber, since its components travel together with one polarization. The beat forms no standing wave with the forward beam, whose polarization and frequencies differ. The beat has four effects, each a check of [the planned chapter](planned/37_two_aom_tones.md).

| Source | Effect |
|---|---|
| The probe of each component | excites the carrier of the atoms that another component cools, off the dark resonance, at a rate that grows as the square of their separation |
| A separation near the axial frequency or near its double | places the carrier or the blue sideband of one component on the narrow resonance that another places at the red sideband |
| The beating F = 2 repumpers, which carry most of the backward power | shift the clock states by a few kilohertz (chapter 8), so that the two-photon detuning δ_eff oscillates at the separation of the tones |
| The light shifts of the backward beam, modulated at that separation | drive the radial motion parametrically near twice a radial frequency, about 2 × <!--v:radial_kHz-->3.3<!--/v--> kHz on the axis and less off it |

A linear amplifier keeps the intermodulation products of the two tones small. The same tones would give Raman sideband cooling several resonances across the core as well, in either its pulsed or its degenerate form.

Raman sideband cooling has its own advantages. Its Raman beams can lie gigahertz from resonance. It has already cooled atoms inside a hollow-core fiber to ⟨n⟩ = 0.25 [Leong 2020]. EIT cooling is studied first here. The [planned chapter on Raman sideband cooling](planned/32_raman_sideband.md) will compute both forms for the same cloud and apparatus with their own optimal settings, and compare.

## Atom number and final occupation

A cloud cools worse than one atom on the axis. Its atoms of high radial energy sample the light far from the axis, where the lattice is shallower and the cooling resonance leaves the red sideband ([chapter 8](../chapters/08_cloud/README.md#cooling-across-the-core)). The depth of the lattice can trade atoms for a lower final occupation. Lowered before the cooling, it releases the atoms whose energy exceeds it. These atoms leave the lattice and are lost to the wall of the core, and they are the atoms of highest radial energy. Raised again adiabatically, the depth restores the axial frequency and the Lamb–Dicke parameter for the atoms that stay. These atoms now sample only the inner part of the core. The procedure is an evaporation without rethermalization, since the atoms do not collide during the cooling. The model treats the atoms as independent. A site may hold several atoms. Each atom of N in one site collides N − 1 times as often as one of two, so that with four atoms in one site one atom in nine to one in five collides during the cooling. The model leaves this out.

| Atoms in one site | Motion | Mean time between collisions of one atom |
|---|---|---|
| 2 | 200/30 µK | <!--v:pair_thermal-->0.25<!--/v--> s |
| 2 | axial ground state | <!--v:pair_ground-->0.12<!--/v--> s, <!--v:pair_factor-->12<!--/v--> times the 10 ms of the cooling |
| 4 | 200/30 µK | <!--v:pair4_thermal-->0.08<!--/v--> s |
| 4 | axial ground state | <!--v:pair4_ground-->0.04<!--/v--> s, <!--v:pair4_factor-->4<!--/v--> times the 10 ms of the cooling |

These times come from `pair_collision_time_s` in [`core/trap.py`](../core/trap.py). The function takes upper bounds on the cross section, the relative speed and the density. The scattering length it uses is about 100 a₀ [van Kempen 2002]. The model does not include the light-assisted collisions that the cooling light could drive between atoms in one site.

Our group studies two ways to improve the axial cooling of a cloud. A lattice in the LP02 mode has a narrower central lobe, which holds the atoms where the cooling light varies little ([the planned chapter](planned/27_lattice_lp02.md)). We observed flat-topped profiles of the guided light at 96 to 97 percent transmission of the coupled light ([Fig. 7 of the README](../README.md#apparatus)). Such profiles would make the lattice and the cooling light nearly uniform across the core ([the planned chapters](planned/README.md)). In a fiber that guides several modes at 1064 nm a flat top may also hold higher modes, which vary from site to site, so that its mode content must be measured first.

## Isotope

The apparatus traps ⁸⁷Rb, and the isotope suits EIT cooling better on three counts. The table compares its ground states with those of ⁸⁵Rb.

| | ⁸⁷Rb | ⁸⁵Rb |
|---|---|---|
| Ground hyperfine splitting [Steck] | 6.835 GHz | 3.036 GHz |
| Ground sublevels | 8 | 12 |

The ground hyperfine splitting of ⁸⁷Rb keeps each tone more than twice as far from the transitions of the other ground hyperfine level. The scattering by these couplings falls as the square of the detuning. At the optimum of chapter 7 they already account for half of the rate at which the light excites |1,−1⟩, the state that holds the dark state ([chapter 7](../chapters/07_f1_interference/README.md#clock-state-light-shifts-and-scattering)). The nuclear spin 3/2 of ⁸⁷Rb gives fewer ground sublevels, and so fewer sublevels into which an atom can leak. And its clock pair |1,−1⟩, |2,+1⟩ is a standard qubit of trapped-atom clocks and memories. The isotope ⁸⁵Rb is the more abundant one, about 72 percent of natural rubidium. It is also the isotope of the Raman sideband cooling inside a hollow-core fiber [Leong 2020]. The [planned chapter on ⁸⁵Rb](planned/33_rb85.md) will optimize the scheme for it with its own settings.

⁸⁵Rb would make the light simpler. Its 3.036 GHz splitting lies within reach of a combination of acousto-optic modulators. The cooling needs a fraction of a microwatt at the atoms, which leaves room for the low diffraction efficiency of acousto-optic modulators at frequencies of hundreds of MHz. The table compares this light with that of the present scheme.

| | One electro-optic modulator, the present scheme | A modulator for every tone, ⁸⁵Rb |
|---|---|---|
| Frequency and power of each tone | tied together, the powers by the modulation index of the electro-optic modulator | its own |
| Unused orders of the electro-optic modulator ([the planned chapter on these orders](planned/15_modulator_sidebands.md)) | carried | none |
| Backward tones | back-reflected | generated for their own direction and launched into the far end of the fiber, with no back-reflection and no bound R ≤ 0.5 ([Back-reflection and the acousto-optic frequency shift](#back-reflection-and-the-acousto-optic-frequency-shift)) |
| Frequencies of the two directions | differ by the acousto-optic frequency shift f_A | different by construction, with no 795 nm standing wave to avoid |

At 6.835 GHz the same scheme takes an electro-optic modulator, or a second laser phase-locked to the first. The modulators and their microwave sources also depend on the frequency, as the table shows.

| Frequency of the modulation | Modulator | Source |
|---|---|---|
| Below 1 GHz | Acousto-optic modulators, whose diffraction efficiency falls at hundreds of MHz | A standard synthesizer and an amplifier of a few watts |
| 3.036 GHz, ⁸⁵Rb | A fiber electro-optic modulator | Synthesizers and amplifiers of the 2 to 4 GHz band, common and inexpensive |
| 6.835 GHz, ⁸⁷Rb | A fiber electro-optic modulator, whose half-wave voltage is higher at this frequency, so that the same modulation index takes more microwave power | Costlier per watt of output. A source multiplied from the same reference carries 20 log₁₀(6.835/3.036) ≈ 7 dB more phase noise |

The tones come from one laser, so its phase noise cancels in the two-photon detuning and that of the microwave source remains. The planned chapter on ⁸⁵Rb will weigh the simpler light against its closer hyperfine level and its larger number of sublevels.

## Lattice wavelength

1064 nm is a wavelength with relatively cheap, narrow-linewidth multi-watt laser sources. The hollow-core fiber guides it with little loss (96 to 97 percent transmission in a 50 cm test fiber, [Apparatus](APPARATUS.md)). 1064 nm also lies far to the red of both D lines. There the scattering of the lattice light is small and its light shift nearly the same for the two clock states. A shorter wavelength between 820 and 900 nm would give a deeper site per unit power, a shorter period and a higher axial frequency. Such a wavelength would thus give a smaller Lamb–Dicke parameter, with more scattering and larger differential light shifts. The [planned chapter on a shorter wavelength](planned/28_shorter_lattice_wavelength.md) will compute this trade-off.

## Ground states

The dark state is a superposition of the two ground sublevels of the Λ system. The cooling needs their two-photon resonance to stay where the settings place it. For the clock pair |1,−1⟩ and |2,+1⟩ the Zeeman shifts nearly cancel, since g_F m_F is +1/2 for both. Their difference comes from the nuclear magnetic moment and the second-order shift. For a stretched pair the resonance moves five hundred times faster ([below](#stretched-states)). The same tones drive the second Λ system, which sets the field tolerance near zero field (chapter 6). The table gives how fast each resonance moves with the field (core/structure.py).

| Pair | Two-photon resonance moves by |
|---|---|
| Clock pair | 2.8 Hz/mG near zero field, vanishing at the clock field of 3.23 G |
| Stretched pair | 1.40 or 2.10 kHz/mG |
| Second Λ system | 1.40 kHz/mG |

An EIT memory on this pair could use |1,−1⟩ as its initial state. The [applications page](APPLICATIONS.md#applications-of-axial-cooling) gives the fraction of the trapped atoms that chapter 10 leaves in that state.

## Transition

The scheme works on both lines of rubidium, and each line has its place in the study.

* **The D2 line** 5S₁/₂ → 5P₃/₂ at 780 nm is the choice of the design to build now. The lasers of the apparatus work there, and its AOM runs near 100 MHz. With a second tone on the EOM the moving cloud reaches ⟨n⟩ = <!--v:design_now-->(3.9 ± 0.1) × 10⁻²<!--/v--> ([chapters 11](../chapters/11_d2_line/README.md) and [13](../chapters/13_second_drive/README.md)).
* **The D1 line** 5S₁/₂ → 5P₁/₂ at 795 nm is the model system. Its two excited hyperfine levels keep the level schemes simple, and chapters 1 to 10 develop the cooling on it.
* **Both lines together** make the long-term design. The D1 line cools, since it reaches the lowest ⟨n⟩. Light at 780 nm reads the temperature. It also empties |1,0⟩ where the field cannot be held to some ten milligauss, and the moving cloud then reaches <!--v:design_later-->(2.1 ± 0.1) × 10⁻²<!--/v--> ([chapter 12](../chapters/12_pump_laser/README.md)). This design needs a laser at 795 nm and an AOM near 480 MHz.

The table compares the excited hyperfine levels of the two lines [Steck].

| | D1 | D2 |
|---|---|---|
| Excited level | 5P₁/₂ | 5P₃/₂ |
| Excited hyperfine levels | F′ = 1 and 2 | F′ = 0 to 3 |
| Their spacing | 817 MHz | 72 to 267 MHz |

A Λ system detuned by tens of megahertz from one excited hyperfine level of D1 therefore stays far from the other, whose paths leave no exact dark state (chapter 7). D2 also has the transition F = 2 → F′ = 3, for which no superposition of the F = 2 sublevels is dark. Light near it therefore scatters from every atom in F = 2. The electronic tensor polarizability vanishes for 5P₁/₂ because J = 1/2. The model neglects the much smaller tensor contribution from hyperfine coupling. The cost is a line strength half that of D2, and the second path through F′ = 1 that chapter 7 computes.

Qiu et al. cooled ⁸⁷Rb in optical tweezers on D2 [Qiu 2026]. A σ⁺ control and a π probe coupled m_F = 1 and 2 within F = 2. With the magnetic field along the fiber a π probe would need an electric field along the fiber. The transverse mode assumed here lacks that component. The two circular polarizations instead connect the clock states through m_F′ = 0.

## Magnetic field direction

Light inside the hollow core travels along z. The guided fundamental mode is nearly a plane wave, so that its electric field is transverse to z. With the field along z, the quantization axis lies along z as well. Each beam can then be purely σ⁺ or purely σ⁻, and neither has a π component. The table gives the leg that each beam drives.

| Leg | Transition | Beam | Polarization |
|---|---|---|---|
| Probe | \|1,−1⟩ → \|2′,0⟩ | backward | σ⁺ |
| Control | \|2,+1⟩ → \|2′,0⟩ | forward | σ⁻ |

Counter-propagation supplies the axial momentum ħ(k_p − k_c) of the two-photon transition ([below](#counter-propagating-probe-and-control)). A transverse component of the field tilts the quantization axis and gives each beam π and opposite-σ components. These components open transitions out of the dark state ([Sect. T.17 of the theory](../theory/d1_line.md#t17-light-along-the-fiber-and-its-selection-rules)). The model of chapter 6 includes such a tilt ([Appendix 6](../chapters/06_second_dark_state/APPENDIX.md)). Chapters 6 and 7 compute the cooling against the field and averaged over field noise. A field across the fiber is a different scheme, discussed below.

## Sign of the field

Reversing the field (B_z → −B_z) with the beams unchanged gives the same physics as keeping the field and exchanging σ⁺ and σ⁻ between the two beams. A rotation by π about an axis across the fiber and then the reflection z → −z map one configuration onto the other. The reflection leaves the lattice site unchanged. The energy of the sublevel |F, m⟩ in the field −B_z equals that of |F, −m⟩ in the field B_z. The reversal therefore acts on the two Λ systems differently. The table compares the field of the optimum of chapter 7 (B_z = <!--v:B_opt-->+59<!--/v--> mG) with the reversed field.

| | Field of the optimum | Field reversed |
|---|---|---|
| Offset of the two-photon resonance of the second Λ system from that of the clock pair | <!--v:second_offset-->+82<!--/v--> kHz | <!--v:second_reversed-->−82<!--/v--> kHz |
| ⟨n⟩ after 10 ms, the four tones held at their frequencies | <!--v:n_forward-->5.2 × 10⁻³<!--/v--> | <!--v:n_reversed-->2.9 × 10⁻²<!--/v--> |

* The clock pair |1,−1⟩ and |2,+1⟩ shifts by nearly the same amount in either field. Its two-photon frequency changes only through the nuclear magnetic moment, by <!--v:clock_reversal-->0.33<!--/v--> kHz at the field of the optimum of chapter 7. The clock Λ system therefore survives the reversal. Its frequency is stationary in the field at B_z = +3.229 G only, the clock field of chapter 5. At −3.229 G it is not.
* The second Λ system couples |1,0⟩ and |2,+2⟩ through |2′,+1⟩. Its two-photon resonance lies +1.40 kHz/mG times B_z from that of the clock pair, so that its offset changes sign with the field. Its control leg |2,+2⟩ → |2′,+1⟩ has the dipole factor 1/6 against 1/4 for the clock pair. Its narrow resonance therefore lies lower. The positive offset compensates this and places the narrow resonances of both Λ systems on the red sideband (chapter 6). The reversed field moves the second one away from it.

With the four tones held at their frequencies, reversing the field raises ⟨n⟩ after 10 ms (table). The searches of chapters 6 and 7 explore both signs of the field. The sign is part of the setting, fixed relative to the helicities of the two beams.

## Two field configurations

Chapters 6 to 8 find two optima of the field along the fiber. The choice between them depends on the apparatus.

| | Near zero field | At high field |
|---|---|---|
| Field of the optimum of chapter 7 | <!--v:low_B-->+59 mG<!--/v--> | <!--v:high_B-->+30.0 G<!--/v--> |
| ⟨n⟩ after 10 ms, chapter 7 | <!--v:low_n-->5.2 × 10⁻³<!--/v--> | <!--v:high_n-->8.2 × 10⁻³<!--/v-->, <!--v:high_factor-->1.58<!--/v--> times higher |
| ⟨n⟩ after 10 ms, cloud of chapter 8 | <!--v:low8_n-->0.10<!--/v--> | <!--v:high8_n-->0.20<!--/v-->, <!--v:high8_factor-->1.94<!--/v--> times higher |

* **Near zero field** the second Λ system \|1,0⟩–\|2′,+1⟩–\|2,+2⟩ lies near two-photon resonance with the clock pair. The atoms that decay into \|1,0⟩ are therefore cooled there as well ([chapter 6](../chapters/06_second_dark_state/README.md)), and ⟨n⟩ after 10 ms is lowest. This resonance moves against that of the clock pair by 1.40 kHz per milligauss ([Sign of the field](#sign-of-the-field)). The field must therefore be held to some ten milligauss in every direction. With the tones held at their frequencies, a quasi-static noise of <!--v:noise_axial7-->25<!--/v--> mG rms along the fiber doubles ⟨n⟩ of one atom on the axis. In the moving cloud an error of 20 mG along the fiber changes ⟨n⟩ by at most <!--v:cloud_held-->12<!--/v--> percent ([chapter 11](../chapters/11_d2_line/README.md#tolerance-to-the-field)). A field across the fiber tilts the quantization axis by the ratio of the two fields. At <!--v:low_B-->+59 mG<!--/v--> this ratio is large for a stray field of a few milligauss ([Transverse magnetic field](#transverse-magnetic-field)).
* **At high field** the field plays another part. Five twelfths of the decays of \|2′,0⟩ leave the atom in \|1,0⟩ or \|1,+1⟩, which only the weak probe empties. Near zero field the probe lies Δ from their transitions and empties them slowly. The second Λ system makes up for it by cooling the atoms in \|1,0⟩ where they are. Near the field at which

  ```math
  \mu_B B = \hbar\Delta
  ```

  the Zeeman shifts bring the probe within about Δ/3 of both transitions, while it stays Δ from that of the clock pair. The cooling light itself thus returns these atoms to the clock pair about ten times faster than at 1 G. The second Λ system no longer cools ([Sect. T.23 of the theory](../theory/magnetic_field.md#t23-the-optimum-at-high-field), [chapter 6](../chapters/06_second_dark_state/README.md#high-field-optimum)). Each return costs scattered photons that heat the atom, so ⟨n⟩ after 10 ms is higher than near zero field although fewer atoms are outside the clock pair. A field noise of tens of milligauss is a relative change of 10⁻³ there. Such a noise moves every transition by tens of kilohertz, against detunings of tens of megahertz. It also tilts the quantization axis by milliradians.
* **For the cloud.** With the atoms spread across the core ([chapter 8](../chapters/08_cloud/README.md#high-field-optimum)), the search at high field ends at <!--v:high8_B-->+35.9 G<!--/v-->. There μ_B B is <!--v:high8_ratio-->1.48<!--/v--> times ħΔ, and the probe and the control meet the transitions out of two of the sublevels into which the atoms leak. The cloud thus widens the gap between the two optima. In the moving cloud ⟨n⟩ at high field is <!--v:cloud_high_factor-->1.8<!--/v--> times that near zero field, and <!--v:cloud_high_lost-->5.9<!--/v--> percent of the atoms are lost against <!--v:cloud_low_lost-->2.0<!--/v--> percent ([chapter 11](../chapters/11_d2_line/README.md#the-moving-cloud)).

**The tolerance at high field.** With the tones held at their frequencies, the table gives the change of ⟨n⟩ after 10 ms at the optimum at high field.

| Change of the field | Change of ⟨n⟩ after 10 ms |
|---|---|
| Axial field moved by <!--v:hf_axial1-->0.2<!--/v--> G | rises by 1 percent |
| Axial field moved by <!--v:hf_axial10-->0.6<!--/v--> G, <!--v:hf_rel10-->2<!--/v--> percent of the field | rises by 10 percent |
| Field of <!--v:hf_trans_B-->1<!--/v--> G across the axis | <!--v:hf_trans-->−9<!--/v--> percent |

The sign of the field matters there as near zero field. With the field reversed to <!--v:hf_rev_B-->−30.0 G<!--/v--> and the settings referred to the shifted transitions, ⟨n⟩ after 10 ms stays at <!--v:hf_rev_n-->0.90<!--/v-->. The reversal exchanges the roles of σ⁺ and σ⁻ ([Sign of the field](#sign-of-the-field)) and moves the tones away from the transitions they empty. The search of chapter 6 that begins at −3.229 G ends near zero field.

**The choice.** The table gives what each optimum asks of the apparatus.

| | Near zero field | At high field |
|---|---|---|
| Field | absolute stability in three directions | tens of gauss along the fiber |
| Means | coils that cancel the background field, with a field sensor in a feedback loop against the noise, or a magnetic shield | a solenoid or a pair of coils, with a current stable to about a percent |
| Further points | — | its switching after the loading of the lattice, and its field at the other parts of the apparatus |

With the tones held, the optimum near zero field cools better below about <!--v:cross_axial-->17<!--/v--> mG rms of field noise along the fiber. For a noise in every direction this bound is <!--v:cross_iso-->12<!--/v--> mG rms in each. Above it the optimum at high field cools better.

**The clock field with a pump.** A σ⁻ pump on F = 1 → F′ = 1 empties |1,0⟩ and |1,+1⟩ in place of the second Λ system. The moving cloud then cools at 3.23 G, to ⟨n⟩ = <!--v:pump_clock-->(2.2 ± 0.1) × 10⁻²<!--/v--> on the D1 line. An error of 1 G along the fiber then changes ⟨n⟩ little ([chapter 12](../chapters/12_pump_laser/README.md#the-magnetic-field)). Coils hold this field, and cancel the stray field across the fiber to about a tenth of a gauss ([chapter 13](../chapters/13_second_drive/README.md#tolerance-to-the-field)). The pump costs a second drive of the EOM or a further laser.

## Counter-propagating probe and control

The dark state depends on the atom's position through the phase difference e^{i(k_p − k_c)z} of the two fields. Co-propagating beams have k_p − k_c ≈ 0, so that the dark state does not couple to the motion and the light only heats. Counter-propagating beams give k_p − k_c ≈ 2k and the effective Lamb–Dicke parameter 2η that the cooling needs ([Sect. T.8 of the theory](../theory/motion.md#t8-the-coupling-of-the-dark-state-to-the-motion)).

## Control and probe power allocation

The control (strong) drives |2,+1⟩ → |2′,0⟩ and the probe (weak) drives |1,−1⟩ → |2′,0⟩. The dark state is close to the state of the weak field and so mostly |1,−1⟩.

| Leg | Transition | Dipole factor |
|---|---|---|
| Control (strong) | \|2,+1⟩ → \|2′,0⟩ | 1/4 |
| Probe (weak) | \|1,−1⟩ → \|2′,0⟩ | 1/12 |

Two considerations favor this assignment, though neither is decisive on its own. A third is symmetric.

* The strong field drives the stronger transition (table). The same control Rabi frequency thus needs a third of the power.
* In the optics of chapter 4 the strong field is the carrier of the forward beam, which carries the full power. The backward beam returns at most R = 0.5 of it.
* The strong field is 6.8 GHz from every transition of the F = 1 sublevel that holds the dark state, which keeps its scattering of the dark state small. The swapped assignment has the same detuning from the F = 2 transitions, so this point favors neither.

A comparison with the swapped assignment re-optimizes every setting in the same apparatus. The planned chapter on [stretched states and swapped roles](planned/30_stretched_swapped.md) makes it.

## A vertical fiber

The fiber stands vertically below the molasses, so that gravity acts along the lattice. Gravity adds mgz to the potential U sin²(k_t z) of each site, with z measured from its minimum. Here m is the mass of the atom, k_t = 2π/λ_t and λ_t = 1064 nm. The table gives the scales that gravity sets against those of the site, with d = λ_t/2 the lattice period.

| Quantity | Expression | Value |
|---|---|---|
| Rise of the minimum of each site above that of the site below | mgd/h | <!--v:gravity_site-->1.14<!--/v--> kHz |
| Axial frequency | ω_z/2π | <!--v:gravity_nu-->301<!--/v--> kHz |
| Depth | U/h | <!--v:gravity_depth-->11.19<!--/v--> MHz |
| Downward shift of the minimum of each site | g/ω_z² | <!--v:gravity_sag-->2.7<!--/v--> pm |
| Coupling of neighboring axial levels | mgz₀/h | <!--v:gravity_coupling-->30<!--/v--> Hz |
| Zero-point amplitude | z₀ = (ħ/2mω_z)^{1/2} | <!--v:gravity_x0-->13.9<!--/v--> nm |
| Lowering of the barrier toward the site below, relative to the depth | | <!--v:gravity_barrier-->5 × 10⁻⁵<!--/v--> |

The radial motion is horizontal. Gravity therefore leaves the cooling unchanged, and the model omits it.

Which beam travels downward does not matter for the cooling. Turning the apparatus upside down with the field and the polarizations reverses k_p − k_c. The coupling to the motion is unchanged because each site is symmetric under z → −z. Only the direction of gravity changes. The polarizations are labeled about the field ([Laboratory frame and notation](#laboratory-frame-and-notation)). A forward beam launched from the other end with the field kept therefore needs the opposite helicity. The choice rests on the power that reaches the atoms. The fiber has a power attenuation coefficient κ, and the atoms lie at a distance ℓ from the end where the forward beam is retro-reflected. Here T_dp is the efficiency of the double pass and of the coupling back into the fiber. The back-reflection R of the model is the fraction of the forward power with which the backward beam arrives at the atoms:

```math
R = T_\mathrm{dp}e^{-2\kappa\ell}.
```

This ratio is highest with the retro-reflection at the end nearer the atoms. The transmission of the fiber in the vacuum chamber at 1064 nm fell from above 50 percent to about 20 percent within six months ([Apparatus](APPARATUS.md#the-guided-mode)). Only the loss between the atoms and the retro-reflecting end and the coupling back into the fiber enter R. Both remain to be measured at 795 nm.

## Sign of the acousto-optic frequency shift

The probe is the upper sideband of the backward beam and the control the carrier of the forward beam. Two-photon resonance therefore requires

```math
f_\mathrm{EOM} + f_A \approx 6.83\ \mathrm{GHz}.
```

With f_A < 0 the backward carrier lies |f_A| below the control. This carrier is the F = 2 repumper. It can be tuned close to the transitions of F = 2 to F′ = 1, about 0.8 GHz below F′ = 2. Being σ⁺, the F = 2 repumper is the only tone that empties |2,−2⟩. The table gives the sublevels that each tone empties with f_A < 0.

| Tone | Carried by | Empties |
|---|---|---|
| F = 2 repumper | backward carrier, σ⁺ | \|2,−2⟩ |
| Control | forward carrier, σ⁻ | \|2,−1⟩, \|2,0⟩ and \|2,+2⟩ |
| Probe | backward upper sideband | \|1,+1⟩ |
| F = 1 repumper | forward upper sideband | \|1,−1⟩, through its off-resonant couplings and faster than any other tone |

The sublevel |1,0⟩ is the dark state of the second Λ system and is cooled where it is ([chapter 6](../chapters/06_second_dark_state/README.md)). The F = 1 repumper then lies far from every transition it can drive and repumps nothing at the optimum. As the upper sideband of the forward beam it cannot be removed. The sublevel |1,−1⟩ that it empties is the main component of the dark state ([chapter 7](../chapters/07_f1_interference/README.md#clock-state-light-shifts-and-scattering)). The transitions of each tone are in the table under Fig. 7.1 of [chapter 7's model](../chapters/07_f1_interference/README.md#model-and-parameters).

With f_A > 0 the F = 2 repumper lies above F′ = 2 instead, far from every F = 2 transition. No tone then empties |2,−2⟩. The F = 1 repumper moves close to F = 1 to F′ = 1. The searches of chapters 4 to 7 allow either sign. For the three initial temperatures they settle at f_A = <!--v:aom_low-->−0.89<!--/v--> to <!--v:aom_high-->−1.02<!--/v--> GHz. Chapter 7 repeats its search from the mirrored setting f_A > 0 and records the result. Such a shift is a double pass in the order −1 of a modulator driven at |f_A|/2 = <!--v:drive_low-->444<!--/v--> to <!--v:drive_high-->511<!--/v--> MHz. Alternatively a quadruple pass goes through the modulator four times, driven at |f_A|/4 = <!--v:drive4_low-->222<!--/v--> to <!--v:drive4_high-->255<!--/v--> MHz.

## Sidebands of the electro-optic modulator

From chapter 4 on the model keeps the carrier and the upper first-order sideband, which carry the four tones. The lower first-order and the second-order sidebands (±2) add tones that the model omits. A forward sideband n and a backward sideband n + 1 differ in frequency as the control and the probe do. They are therefore two-photon resonant like them. These pairs are added incoherently. The largest of their Raman couplings measures the coherence this neglects (`python run.py sidebands` in [chapter 7](../chapters/07_f1_interference/README.md), `all_sidebands` in [`core/d1.py`](../core/d1.py)). The table gives the omitted orders at the optimum of chapter 7, with the modulation index β = <!--v:sb_beta-->0.333<!--/v-->.

| Omitted orders | Value |
|---|---|
| Share of the power of each beam | <!--v:sb_share-->2.7<!--/v--> percent |
| Change of ⟨n⟩ after 10 ms when added as tones | <!--v:sb_change-->+0.03<!--/v--> percent |
| Largest Raman coupling of a pair, against that of the probe and the control through \|2′,0⟩ | <!--v:sb_raman-->0.93<!--/v--> percent |

This test holds at the modulation index of chapter 7 only. The omitted orders carry <!--v:sb_share8-->24<!--/v--> percent of the power of each beam at the optimum of chapter 8 (β = <!--v:sb_beta8-->1.05<!--/v-->). They carry <!--v:sb_share9-->7<!--/v--> percent at that of chapters 9 and 10 (β = <!--v:sb_beta9-->0.53<!--/v-->). Their effect on the cooling there is not computed. These shares hold for an ideal phase modulation. [The planned chapter on these orders](planned/15_modulator_sidebands.md) adds them with their phases and detunings.

## Transverse magnetic field

With the field along x across the fiber, the quantization axis is x. A beam traveling along z can then drive two kinds of transitions. Light polarized along the field drives π transitions. Light polarized across it along y drives σ⁺ and σ⁻ transitions in equal parts and with a fixed relative phase. No polarization of a beam along z is purely σ⁺ or purely σ⁻ about x, since that would need an electric field along z. Light circularly polarized about z splits into π with half its intensity and σ⁺ and σ⁻ with a quarter each. With the sublevels labeled about x, the table lists the Λ systems that a probe from F = 1 and a control from F = 2 can drive.

| Legs | Pairs | Two-photon shift with the field | Remarks |
|---|---|---|---|
| π on both | \|1,m⟩ and \|2,m⟩ through \|F′,m⟩ | ±1.40 kHz/mG for m = ±1 | The pair \|1,0⟩ and \|2,0⟩, whose frequency depends on the field only to second order, is excluded, since the transitions \|1,0⟩ → \|1′,0⟩ and \|2,0⟩ → \|2′,0⟩ vanish. |
| π on one, σ on the other | \|1,m⟩ and \|2,m ± 1⟩ | 0.70 or 2.10 kHz/mG | The stretched pair \|1,+1⟩ and \|2,+2⟩ through \|2′,+2⟩, with a π control and a probe across the field, is of this kind. The σ⁻ half of its probe also drives \|1,+1⟩ → \|F′,0⟩. |
| σ on both, with both beams polarized across the field and therefore parallel | the clock pair \|1,−1⟩ and \|2,+1⟩ and its mirror \|1,+1⟩ and \|2,−1⟩, driven together through \|F′,0⟩ with \|1,0⟩ and \|2,±2⟩ beside them | — | The pair \|1,0⟩ and \|2,0⟩ has no dark state, because its paths through \|F′,+1⟩ and \|F′,−1⟩ have dark states of opposite sign. |

A transverse field thus offers a π leg, which no beam has with the field along the fiber. On this leg every sublevel of F = 1 has an allowed transition (|1,0⟩ → |2′,0⟩ included). With both beams polarized across the field, the clock pair and its mirror pair stay two-photon resonant and insensitive to the field at first order (last row of the table). The two pairs are driven together through the sublevels |F′,0⟩, which further transitions share. A field across the fiber therefore keeps the clock pair but does not isolate it, as the field along the fiber does. Whether the two pairs keep a common dark state depends on the excited level and on the relative phases of their paths. The chapters do not compute it. The Λ systems of the first two rows move with the field by 0.70 to 2.10 kHz/mG, as the second one does along the fiber. In every configuration several Λ systems share the excited sublevels. The scheme needs transverse coils that are homogeneous over the region of the fiber that the atoms occupy, with the axial field compensated. It also needs a linear polarization of each beam at the atoms, held along or across the field and measured through the fiber in both directions. Any rotation of this polarization mixes π and σ. The back-reflection bound R ≤ 0.5 does not depend on the field. The bound comes from the retro-reflection, and a backward beam launched into the far end of the fiber removes it in either geometry. The table compares the model of the chapters with what a field across the fiber needs.

| | Model of the chapters | Field across the fiber |
|---|---|---|
| Coherence of the tones | only within the clock Λ system and the second one, which the field along the fiber selects | on every sublevel |
| Every other coupling | through its rate and light shift | — |
| Dipole patterns of the scattered photons | about the fiber axis | about the field |

The chapters do not compute a field across the fiber.

## Stretched states

The excited sublevel |2′,+2⟩ has no partner in F′ = 1, which ends at m′ = +1. A Λ system through it therefore has a single excited state and an exact dark state. Such a system lacks the second path through F′ = 1 that chapter 7 adds to the clock pair. Three ground sublevels reach |2′,+2⟩ with the dipole factors of the table. These factors are also the branching ratios of its decay.

| Ground sublevel | Polarization | Dipole factor to \|2′,+2⟩ |
|---|---|---|
| \|1,+1⟩ | σ⁺ | 1/2 |
| \|2,+2⟩ | π | 1/3 |
| \|2,+1⟩ | σ⁺ | 1/6 |

A probe on |1,+1⟩ and a control on one of the two F = 2 sublevels form a stretched Λ system, and the field direction decides which:

* **Field along the fiber.** The control must drive σ⁺ from |2,+1⟩, so that both beams are σ⁺ about the field. Every sublevel is then pumped toward m = +2. The sublevel |2,+2⟩ has no σ⁺ transition on the D1 line. It collects the atoms and stops the cooling. It must be emptied by a third tone with a σ⁻ component or by a tilt of the field. A tilt gives every beam a π component. The pair |1,+1⟩ and |2,+1⟩ moves by 1.40 kHz/mG.
* **Field across the fiber.** A control polarized along the field drives π from |2,+2⟩, and a probe polarized across it drives σ⁺ from |1,+1⟩. No sublevel is dark to both beams, so that two tones suffice. The sublevel |2,0⟩ empties only through F′ = 1 and more slowly, since its π transition to |2′,0⟩ vanishes. The σ⁻ half of the probe also drives |1,+1⟩ → |F′,0⟩ and the mirror system |1,−1⟩ and |2,−2⟩. The pair |1,+1⟩ and |2,+2⟩ moves by 2.10 kHz/mG.
* **Field almost across the fiber.** A probe circularly polarized about the fiber axis has more σ⁺ than σ⁻ about the field. At the angle θ of the field from the axis its intensity divides as

  ```math
  \sigma^+: \frac{(1 + \cos\theta)^2}{4}, \qquad \sigma^-: \frac{(1 - \cos\theta)^2}{4}, \qquad \pi: \frac{\sin^2\theta}{2}.
  ```

  The excess of σ⁺ favors the system at m = +2 over its mirror, at the cost of the π component.

The tones of the present optics fit the field across the fiber. A forward beam polarized along the field carries the control and the F = 1 repumper as π light. The retro-reflection through the quarter-wave plate returns it polarized across the field, as the probe and the F = 2 repumper need. Without the electro-optic modulator, two tones from acousto-optic modulators 6.83 GHz apart can drive the stretched system across the field alone. For instance, two double passes near 1.71 GHz in opposite orders could give them. Launching the backward tone into the far end of the fiber then frees its power and polarization and removes the bound R ≤ 0.5. The low efficiency of acousto-optic modulators near 2 GHz matters little, since the tones need about a microwatt at the atoms. Both stretched pairs move with the field about as fast as the second Λ system of the clock scheme, which already sets the field tolerance of chapters 6 and 7. The chapters do not compute these schemes.

## Back-reflection and the acousto-optic frequency shift

One laser, one fiber electro-optic modulator (EOM) and a retro-reflection through an acousto-optic modulator (AOM) generate the four tones of the scheme. The other orders of the EOM add tones that the model omits ([above](#sidebands-of-the-electro-optic-modulator)). The forward beam carries the carrier of the EOM and its +1 sideband. After a double pass through the AOM and a quarter-wave plate, a fraction R of it returns along −z shifted in frequency by f_A. The table gives the tone that each order carries in each beam.

| Beam | Direction | Carrier of the EOM | +1 sideband |
|---|---|---|---|
| Forward | +z | control | F = 1 repumper |
| Backward, a fraction R shifted by f_A | −z | F = 2 repumper | probe |

Two frequencies in two directions thus give the counter-propagating probe and control that the cooling needs and two repumpers. At the optimum the F = 2 repumper and the probe empty the sublevels into which the atoms leak. The F = 1 repumper lies far from its transitions and mainly adds scattering ([above](#sign-of-the-acousto-optic-frequency-shift)). As the upper sideband of the forward beam it cannot be removed, and it scatters from the dark state more than any other tone (chapter 7). The design has five further consequences.

| Consequence | Explanation |
|---|---|
| **The tones are phase coherent by construction.** | The dark state requires it. No second laser has to be locked to the first. |
| **No fiber Bragg grating** separates the probe from the control. | None has to be stabilized against temperature and strain. |
| **No standing wave of the cooling light.** | The quarter-wave plate returns the light with the opposite circular polarization about the field, σ⁺ against σ⁻. The AOM returns it at other frequencies. With polarizations of the same kind and no shift, each tone would return at its own frequency. Each tone would form a standing wave of period 398 nm, incommensurate with the 532 nm period of the lattice. Every site would then see another intensity and another light shift. |
| **The tones are tied together** through f_EOM, f_A and R. | A fiber Bragg grating that separated the probe from the control would free their Rabi frequencies and detunings. The cost would be its stabilization and repumpers generated separately ([a fiber Bragg grating](planned/24_separated_probe_control.md)). Further AOMs or a second radio-frequency tone on the AOM could generate them, for instance ([two tones on the AOM](planned/37_two_aom_tones.md)). [Optics on the fiber axis](OPTICS.md) computes one split of the laser before the fiber. Every chapter that optimizes the back-reflection takes it at its bound R = 0.5, which a smaller double-pass efficiency would lower. |
| **The back-reflection sits at an engineering bound.** | Every search on the D1 line from chapter 4 on ends at R = 0.5, and so do the searches of the cloud on the D2 line. R is the product of the two diffraction efficiencies of the double pass, the other transmissions and the coupling back into the fiber. With lossless optics elsewhere each pass must still diffract about 71 percent. The default optima of chapters 4 to 10 place the radio frequency of the AOM between <!--v:aom_rf_low-->450<!--/v--> and <!--v:aom_rf_high-->492<!--/v--> MHz for the order −1. On the D2 line it lies near 100 MHz ([chapter 11](../chapters/11_d2_line/README.md#the-optima-of-the-two-lines)). R has not been measured in the apparatus. [A planned chapter](planned/18_back_reflection.md) maps the cooling against R. |

The back-reflection needs a double pass through the AOM and a coupling back into the hollow core at the far end of the fiber. Its bound R ≤ 0.5 rests on the efficiencies of both steps ([Limitations](LIMITATIONS.md#effects-omitted-from-the-cooling-models)). The design therefore also considers configurations that separate the probe and the control before the fiber. Each beam then enters its own end of the fiber, and each repumper is a separate tone. [The planned chapter on these separations](planned/24_separated_probe_control.md) optimizes each configuration of the table in the same model as the back-reflection and compares their optima.

| Configuration | Principle | What it requires |
|---|---|---|
| Back-reflection, chapters 4 to 13 | A fraction R ≤ 0.5 of the forward beam returns along −z, shifted by f_A. Its +1 sideband is the probe | A double pass through the AOM and the coupling back into the hollow core |
| EOM at the first zero of J₀, β ≈ 2.405 | The laser is split before the EOM. On the modulated branch this index leaves no carrier, and the +1 sideband is the probe. The other branch is the control | A microwave power held at the zero. An error in β restores part of the carrier |
| Fiber Bragg grating | After the EOM a narrow grating reflects the carrier toward one end of the fiber as the control. It transmits the +1 sideband toward the other end as the probe | A grating stabilized against temperature and strain, so that its reflection band stays on the carrier |
| Single-sideband modulator | The laser is split before the modulator. On the modulated branch two Mach–Zehnder modulators in parallel are driven in quadrature. They suppress the carrier, the second orders and the −1 sideband. The +1 sideband is the probe | Its three biases locked at their working points |
| Unbalanced Mach–Zehnder interferometer | After the EOM a path difference of c/(2 f_EOM) sends the carrier to one port and the first sidebands to the other. The carrier is the control and the +1 sideband the probe | A path difference locked to a small fraction of a wavelength, and a high visibility |
| Filter cavity | After the EOM a Fabry–Pérot cavity resonant with the +1 sideband transmits it as the probe. It reflects the carrier as the control | A cavity locked to the sideband, with a linewidth far below f_EOM and no other order of the EOM at a resonance |
| Injection lock | The laser is split before the EOM. On the modulated branch a second laser is injection locked to the +1 sideband, and its output is the probe. The other branch is the control | A second laser whose free-running frequency stays within the locking range of the sideband |

- [Okaba 2014] S. Okaba, T. Takano, F. Benabid, T. Bradley, L. Vincetti, Z. Maizelis, V. Yampol'skii, F. Nori, and H. Katori, Nat. Commun. **5**, 4096 (2014).
- [Leong 2020] W. S. Leong, M. Xin, Z. Chen, S. Chai, Y. Wang, and S.-Y. Lan, Nat. Commun. **11**, 5295 (2020).
- [Wang 2022] Y. Wang, S. Chai, T. Billotte, Z. Chen, M. Xin, W. S. Leong, F. Amrani, B. Debord, F. Benabid, and S.-Y. Lan, Phys. Rev. Research **4**, L022058 (2022).
- [Xin 2025] M. Xin, W. S. Leong, Z. Chen, Y. Wang, and S.-Y. Lan, Nat. Phys. **21**, 63 (2025).
- [Pache 2026] L. Pache, A. Glicenstein, P. Schneeweiss, J. Volz, A. Rauschenbeutel, and R. Pennetta, PRX Quantum **7**, 043010 (2026).
- [Morigi 2000] G. Morigi, J. Eschner, and C. H. Keitel, Phys. Rev. Lett. **85**, 4458 (2000).
- [Roos 2000] C. F. Roos, D. Leibfried, A. Mundt, F. Schmidt-Kaler, J. Eschner, and R. Blatt, Phys. Rev. Lett. **85**, 5547 (2000).
- [Monroe 1995] C. Monroe, D. M. Meekhof, B. E. King, S. R. Jefferts, W. M. Itano, D. J. Wineland, and P. Gould, Phys. Rev. Lett. **75**, 4011 (1995).
- [Hamann 1998] S. E. Hamann, D. L. Haycock, G. Klose, P. H. Pax, I. H. Deutsch, and P. S. Jessen, Phys. Rev. Lett. **80**, 4149 (1998).
- [Vuletić 1998] V. Vuletić, C. Chin, A. J. Kerman, and S. Chu, Phys. Rev. Lett. **81**, 5768 (1998).
- [Kerman 2000] A. J. Kerman, V. Vuletić, C. Chin, and S. Chu, Phys. Rev. Lett. **84**, 439 (2000).
- [van Kempen 2002] E. G. M. van Kempen, S. J. J. M. F. Kokkelmans, D. J. Heinzen, and B. J. Verhaar, Phys. Rev. Lett. **88**, 093201 (2002).
- [Qiu 2026] E. H. Qiu et al., [PRX Quantum **7**, 020358 (2026)](https://doi.org/10.1103/fd15-4g1n).
- [Steck] D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), available online at https://steck.us/alkalidata.
