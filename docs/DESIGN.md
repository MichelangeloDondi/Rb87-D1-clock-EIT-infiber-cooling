# Design choices

The apparatus and the model rest on a few choices. This page begins with the design to build now and then gives the physical basis of each choice and its alternatives.

## The design to build now

![The path of the cooling light through the modulators and the fiber](../images/optics_path.png)

*__Fig. 1. The design to build now.__ One laser, one electro-optic modulator (EOM) with two drives and one acousto-optic modulator (AOM) make the five tones, in a field along the fiber. The width of each line follows the logarithm of its power ([modulators](MODULATORS.md#the-path-of-the-cooling-light)).*

The design cools the clock pair |1,−1⟩, |2,+1⟩ on the D2 line. The laser at 780 nm is the control and lies <!--v:light_laser-->156<!--/v--> MHz below the transition F = 2 → F′ = 3 of the free atom. The EOM has one drive at <!--v:light_f1-->7.10<!--/v--> GHz with the index <!--v:light_beta-->0.30<!--/v--> and one at <!--v:light_f2-->6.58<!--/v--> GHz with the index <!--v:light_beta2-->0.077<!--/v-->. Half of the light returns through the AOM, which shifts it by <!--v:light_shift-->−267<!--/v--> MHz. The field is <!--v:light_field-->4.4<!--/v--> G.

In ideal conditions the cloud reaches ⟨n⟩ = <!--v:fair_ideal_cn-->0.016<!--/v-->, the mean from 7 to 10 ms of cooling. [Chapter 14](../chapters/14_polarization/README.md#optimized-light-at-each-purity) finds these settings, and [chapter 24](../chapters/24_tolerances/README.md) gives the tolerance of each parameter of the light. They have to be optimized again for the returned light and the purity of a real apparatus ([first experiment](FIRST_EXPERIMENT.md#order-of-the-measurements)). [Simulation of one apparatus](TESTING.md#simulation-of-one-apparatus) prints every tone and cools a cloud in this light.

## Laboratory frame and notation

The fiber axis is z. The forward beam carries the control and travels along +z. The backward beam carries the probe and travels along −z. Sublevels |F, m⟩ and polarizations are both labeled about +z. A field component q = +1 (σ⁺), 0 (π) or −1 (σ⁻) drives the transitions |F, m⟩ → |F′, m + q⟩, for either direction of the beam. The magnetic field is the signed component B_z along +z. Reversing the field therefore reverses the Zeeman shift of every sublevel and leaves the transitions that each beam drives unchanged.

Frequencies are quoted as ω/2π. A detuning is the frequency of the tone minus that of its transition at the atom,

```math
\Delta = \omega_\mathrm{tone} - \omega_\mathrm{transition},
```

so that Δ > 0 lies to the blue. The narrow resonance of the dressed atom has the light shift δ₊ and the width γ.

## Cooling scheme

Other methods have cooled rubidium atoms inside a hollow-core fiber. Leong et al. brought the axial motion of ⁸⁵Rb from ⟨n⟩ = 3.3 to 0.25 in 120 cycles of Raman sideband cooling [Leong 2020]. Wang et al. lowered the radial temperature to 1.1 µK by gray molasses and delta-kick cooling [Wang 2022]. This prolonged the interrogation time of an atom interferometer inside the fiber by three orders of magnitude, to 20 ms.

This study designs for the fiber a scheme that, to our knowledge, has not been used there. It cools by electromagnetically induced transparency (EIT). In a free-space lattice a quantum gas formed in less than 10 ms, starting with EIT cooling [Xin 2025]. Near an optical nanofiber EIT cooling raised the storage time of Cs atoms from 79 to 400 ms with free-space beams, and from 50 to 131 ms with guided light [Pache 2026].

EIT cooling and Raman sideband cooling both remove motional quanta through a two-photon transition between two ground sublevels, and both return the atom by spontaneous emission. They differ in how selective the transition is. EIT cooling is continuous. Its narrow resonance is 39 kHz wide at the optimum of chapter 7, while the anharmonic shift of the red sideband is about 2 kHz per quantum. One setting therefore cools every occupied level at once, and it removes quanta fastest from the highest of them [Morigi 2000, Roos 2000]. Resolved Raman sideband cooling addresses the red sideband with a resonance narrow enough to resolve it [Monroe 1995, Hamann 1998]. A pulse then transfers one level fully and the others in part, so that the sequence must be adapted as the cloud cools. Degenerate Raman sideband cooling is continuous and requires the Zeeman splitting to equal the axial frequency [Vuletić 1998, Kerman 2000]:

```math
|g_F|\mu_B B = \hbar\omega_z.
```

One setting of EIT cooling therefore serves many axial temperatures. The optimum of chapter 7 was found at 200/30 µK. An atom that starts from ⟨n⟩ = <!--v:transfer_nh-->3.97<!--/v--> reaches <!--v:transfer_h-->6.3 × 10⁻³<!--/v--> with it, compared with <!--v:own_h-->5.5 × 10⁻³<!--/v--> with the settings found for that start. From ⟨n⟩ = <!--v:transfer_nc-->0.63<!--/v--> the two values are <!--v:transfer_c-->4.8 × 10⁻³<!--/v--> and <!--v:own_c-->4.5 × 10⁻³<!--/v--> ([chapter 7](../chapters/07_f1_interference/README.md)).

This advantage is smaller across the core (Fig. 2). The light shift that places the narrow resonance falls about as the intensity of the control over its detuning, while the axial frequency falls as the square root of the depth. On the D1 line the resonance therefore meets the red sideband at one distance from the axis only, which an atom crosses many times during the cooling. The same holds for a resonance that the laser frequencies or the field place. On the D2 line the light shifts through F′ = 3 keep the resonance within <!--v:follow_kHz-->18<!--/v--> kHz of the red sideband from the axis to 14 µm ([chapter 34](../chapters/34_cooling_channels/README.md#the-rate-across-the-core)). [Chapter 37](../chapters/37_best_scheme/README.md) compares both schemes for the moving cloud, with the settings of each optimized for every condition. In pure light the Raman pulses reach a lower ⟨n⟩ in ⁸⁷Rb. With light of the same laser the pulses and EIT cooling of the stretched pair reach about the same value at an extinction ratio of 10 dB and in clouds of 10⁵ atoms. The pulses reach the lower one in <!--v:pulses_near_wins-->23<!--/v--> of 32 assumed sets of conditions. They need a timed sequence, with a further laser or with light of the cooling laser through AOMs.

<img src="../images/schemes.png" alt="The red sideband of an atom across the core, and the resonances that cool it" width="430">

*__Fig. 2. The cooling resonance across the core.__ The red sideband of an atom lies at the local axial frequency (dashed). The narrow resonance of EIT cooling (solid, with its width) is computed at the settings of chapter 10 on the D1 line. In Raman sideband cooling the lasers or the field fix the resonance (dotted, at an arbitrary value). The shaded area is the radial distribution of the atoms at 200/30 µK.*

A second radio-frequency tone on the AOM brings back further probe lines, resonant with the red sideband at other distances from the axis. The probe of one line excites the atoms that another cools. In [chapter 18](../chapters/18_initial_temperature/README.md#second-drive-tone-on-the-aom) the second tone lowers ⟨n⟩ of no cloud around the settings of one tone.

## Cooling inside the fiber

The cooling light leaves the fiber at its tip and overlaps the atoms trapped above it. The scheme does not cool them there, for two reasons.

The first is the motion. Above the tip the beams diverge. At the molasses, <!--v:tip_height-->7<!--/v--> mm above the tip, the radius of the lattice beams is <!--v:tip_w-->126<!--/v--> µm. This is <!--v:tip_wider-->6.6<!--/v--> times that of the guided mode, so that the lattice is <!--v:tip_shallower-->44<!--/v--> times shallower at the same power. Its axial frequency is <!--v:tip_wz-->45<!--/v--> kHz, and the Lamb–Dicke parameter of a 780 nm photon grows from <!--v:tip_eta0-->0.11<!--/v--> to <!--v:tip_eta-->0.29<!--/v-->. The cooling needs

```math
(2\eta)^2\left(2\langle n\rangle + 1\right) \ll 1
```

for its two counter-propagating beams. The left side is <!--v:tip_param0-->0.2<!--/v--> for the cloud in the fiber and <!--v:tip_param-->1.3<!--/v--> for the atoms at the molasses.

The second is the light. The diverging beam changes its intensity along the column of atoms, so that one setting cannot serve all of them. In the fiber the guided mode keeps the light and the lattice the same along the axis.

## Atom number and final occupation

![The mean axial occupation against the number of partners in a site, and the occupation that one collision leaves against the time](../chapters/23_density/images/fig2_clouds.png)

*__Fig. 3. Collisions between the atoms of a site.__ (a) Simulated ⟨n⟩ between 7 and 10 ms at 200/30 µK against the number of partners in a site. The upper axis gives the atoms in a cloud of the length of the molasses. (b) The mean occupation Δn that one collision of an atom in n = 0 leaves after the time t ([chapter 23](../chapters/23_density/README.md)).*

A cloud reaches a higher ⟨n⟩ than one atom on the axis, since its atoms sample the light far from the axis ([chapter 8](../chapters/08_cloud/README.md#cooling-across-the-core)). A lattice lowered before the cooling releases the atoms of highest radial energy. With the light optimized for it this does not lower ⟨n⟩ ([chapter 16](../chapters/16_light_powers/README.md#lower-lattice-power-after-the-capture)).

A site may hold several atoms. With two of them, one atom collides once in <!--v:pair_thermal-->0.25<!--/v--> s at 200/30 µK and in <!--v:pair_ground-->0.12<!--/v--> s in the axial ground state. These times follow from the scattering length of about 100 a₀ [van Kempen 2002] and upper bounds for the speed and the density ([`core/trap.py`](../core/trap.py)). The latter is <!--v:pair_factor-->12<!--/v--> times the 10 ms of the cooling, and the collisions are still significant, since each gives an atom about two axial quanta. Every partner in the site raises ⟨n⟩ by <!--v:dn_low-->0.005<!--/v--> to <!--v:dn_high-->0.011<!--/v--> ([chapter 23](../chapters/23_density/README.md)). A low ⟨n⟩ therefore requires few atoms in each site.

Two changes of the guided light can improve the axial cooling of a cloud. A lattice in the LP₀₂ mode has a narrower central lobe, which holds the atoms where the cooling light varies little. In it the D2 cloud reaches <!--v:lo_n-->0.014<!--/v--> with <!--v:lo_W-->0.21<!--/v--> W per beam, compared with <!--v:lo_study-->0.017<!--/v--> in LP₀₁ with the light optimized in both modes ([chapter 25](../chapters/25_lp02_lattice/README.md)). We also observed flat-topped profiles of the guided light at 96 to 97 percent transmission ([the apparatus](APPARATUS.md#photographs-of-the-trap-and-of-the-guided-light)). Such light is nearly uniform across the core. Part of it is in a higher mode, which changes the depth from site to site ([chapter 19](../chapters/19_guided_mode/README.md)).

## Transition

![The excited sublevels of the D1 and the D2 line on one frequency scale](../images/lines.png)

*__Fig. 4. The excited levels of the two lines.__ (a) The D1 line. (b) The D2 line. Each sublevel is drawn without the light of the lattice (gray) and at an antinode on the axis (thick), from the diagonalization near zero field. The dashed line is the frequency at which the probe and the control meet at the optimum of each line near zero field. In the design to build now it lies near +100 MHz.*

The lasers of the apparatus work at 780 nm, so that the design to build now cools on the D2 line. With optimized light the clock pair reaches <!--v:eq_d2_clock_eom_pure-->0.016<!--/v--> there and <!--v:eq_d1_clock_eom_pure-->0.020<!--/v--> on the D1 line, and with independent tones <!--v:eq_d2_clock_aoms_pure-->0.011<!--/v--> and <!--v:eq_d1_clock_aoms_pure-->0.015<!--/v--> ([chapter 14](../chapters/14_polarization/README.md#optimized-light-at-each-purity)).

The D1 line at 795 nm is the model system and the cooling line of the long-term design, since one probe serves more atoms there ([chapter 26](../chapters/26_optical_depth/README.md)). Light at 780 nm then empties |1,0⟩, which takes a second laser and an AOM near 480 MHz. The cloud reaches <!--v:design_later-->(2.1 ± 0.1) × 10⁻²<!--/v--> at the clock field and <!--v:eq_d1_clock_laser_pure-->0.016<!--/v--> in light optimized over all fields. One percent of the light in LP₀₂ raises ⟨n⟩ to between <!--v:lp_laser-->0.032<!--/v--> and <!--v:lp_laser_worst-->0.034<!--/v-->, by the launch ([chapter 19](../chapters/19_guided_mode/README.md#light-optimized-for-two-modes)).

One more independent tone gives the clock pair <!--v:free_d1_shifted-->0.0049<!--/v-->, and <!--v:lp_toned_clock-->0.0082<!--/v--> with one percent in LP₀₂ ([chapter 34](../chapters/34_cooling_channels/README.md#light-shift-by-a-further-tone)). Circular lattice light gives the stretched pair <!--v:use_circle_d1-->0.0034<!--/v-->, and <!--v:use_circle_free-->0.0026<!--/v--> with free tones ([chapter 39](../chapters/39_circular_lattice/README.md#the-stretched-pair-in-circular-light)).

On the D1 line F′ = 1 lies 817 MHz from F′ = 2 (Fig. 4). On the D2 line the neighbors of F′ = 2 lie 157 and 267 MHz away [Steck]. The transition F = 2 → F′ = 3 has no dark superposition of the F = 2 sublevels, so that light near it scatters from every atom in F = 2. The tensor polarizability vanishes for 5P₁/₂ and splits the sublevels of 5P₃/₂.

## Isotope

The apparatus traps ⁸⁷Rb, which suits EIT cooling. Its ground hyperfine splitting is 6.835 GHz, against 3.036 GHz for ⁸⁵Rb [Steck]. Each tone therefore lies more than twice as far from the transitions of the other ground level, and the scattering falls as the square of this detuning. ⁸⁷Rb also has 8 ground sublevels against 12.

An EOM for each beam makes independent tones, and so do five AOMs for ⁸⁵Rb or six for ⁸⁷Rb ([chapter 33](../chapters/33_aom_light/README.md)). With an EOM the microwave source for ⁸⁷Rb carries more phase noise than that for ⁸⁵Rb from the same reference, by

```math
20\log_{10}\frac{6.835}{3.036} \approx 7\ \mathrm{dB}.
```

[Chapter 31](../chapters/31_rubidium85/README.md) cools ⁸⁵Rb with the light of one laser and an EOM. With one atom in a site its clouds reach a higher ⟨n⟩ than those of ⁸⁷Rb. The same vapor gives 2.6 times more ⁸⁵Rb, whose atoms heat each other less. With independent tones the clouds of both isotopes reach the same ⟨n⟩ on the D1 line ([chapter 33](../chapters/33_aom_light/README.md#both-isotopes-from-the-same-vapor)).

## Lattice wavelength

![The mean axial occupation of the schemes against the depth and the wavelength of the lattice, with the light optimized in each lattice and with the light held, and the depths that each scheme tolerates with its light held](../images/depth.png)

*__Fig. 5. Depth and wavelength of the lattice.__ Simulated ⟨n⟩ from 200/30 µK (a) and (b) against the depth at 1064 nm and (c) against the wavelength at the depth of the study. The thick lines have every setting of the light optimized in each lattice, and the thin lines keep the tones of the study. (d) The depths within which ⟨n⟩ with the light held stays below 1.5 times its value at the depth of the study ([chapter 28](../chapters/28_lattice_map/README.md)).*

At 1064 nm narrow-linewidth lasers of several watts are available. The 50 cm test fiber transmitted 96 to 97 percent of this light, with the coupling included ([apparatus](APPARATUS.md#the-guided-mode)). The wavelength lies far to the red of both D lines, scatters little and shifts the two clock states almost equally.

A shorter wavelength lowers ⟨n⟩ further. At <!--v:tw_nm-->852<!--/v--> nm the depth of the study takes <!--v:tw_power-->0.17<!--/v--> W per beam, and relative to this depth both lines shift about half as much. With the light optimized in each lattice the clock pair of the D2 line reaches <!--v:lat_nm_852_d2c-->0.011<!--/v--> there, compared with <!--v:lat_at_0.5_d2c-->0.015<!--/v--> at 1064 nm ([chapter 28](../chapters/28_lattice_map/README.md#the-light-optimized-in-each-lattice)). With <!--v:lat_deep_W-->0.47<!--/v--> W it reaches <!--v:lat_deep_clock-->0.0091<!--/v-->, with <!--v:lat_deep_share_clock-->96<!--/v--> percent of the thermal atoms in the axial ground level.

## Depth of the lattice

Each lattice beam carries 0.5 W in the fiber. A weaker lattice loses atoms, and a deeper one at 1064 nm mixes the excited sublevels of the D2 line ([chapter 16](../chapters/16_light_powers/README.md#the-power-of-the-lattice)). A field of about 10 G separates them again ([chapter 28](../chapters/28_lattice_map/README.md#the-tensor-light-shift)). With light set for it ⟨n⟩ of the clock pair lies between <!--v:lat_range_lo_d2c-->0.015<!--/v--> and <!--v:lat_range_hi_d2c-->0.018<!--/v--> from 0.25 to 2 W per beam.

The light has to match the depth at the atoms. With its light held the design to build now tolerates a depth that is lower by <!--v:lat_tol_lo_d2c-->16<!--/v--> or higher by <!--v:lat_tol_hi_d2c-->41<!--/v--> percent ([chapter 28](../chapters/28_lattice_map/README.md#tolerance-to-the-lattice-depth)). If the depth is uncertain, the light is best set for the lowest expected one.

## Polarization of the lattice

![The light shift of the transition of the clock pair against the field in linear and circular lattice light, and the field at which it vanishes against the wavelength](../chapters/39_circular_lattice/images/fig1_shift.png)

*__Fig. 6. Light shift of the transition of the clock pair in the lattice.__ (a) The calculated shift on the axis against the field, for linear light and for both senses of circular light. (b) The field at which it vanishes in σ⁺ light, against the wavelength ([chapter 39](../chapters/39_circular_lattice/README.md)). The squares were measured by Dudin et al. (2010) and Chicireanu et al. (2011), references [1] and [2] of chapter 39.*

The design to build now keeps linear and parallel lattice light, which has no vector light shift. This light mixes the excited sublevels, and it shifts the two clock states by <!--v:use_shift-->820<!--/v--> Hz against each other. Circular light at the right field removes both and lets the clock pair store light for tens of milliseconds ([chapter 39](../chapters/39_circular_lattice/README.md)). The other sense of this light gives the stretched pair of the D1 line the light shift that its cooling needs across the core. Circular light takes a half-wave and a quarter-wave plate in each arm of the lattice, before the dichroic mirror.

## Ground states

<img src="../images/pairs.png" alt="The shift of the two-photon resonance of four pairs of ground sublevels against the error of the field" width="430">

*__Fig. 7. Two-photon resonances and the error of the field.__ The shift of the resonance of each pair, from the diagonalization at the depth of the lattice. The pair |1,+1⟩, |2,+2⟩ is drawn with the clock pair and the second Λ system. The dotted line is the width of the narrow resonance at the optimum of chapter 7. A pair keeps the cooling as long as its line stays well below it.*

The dark state is a superposition of two ground sublevels, and the cooling needs their two-photon resonance to stay where the settings place it. For the clock pair |1,−1⟩ and |2,+1⟩ the Zeeman shifts nearly cancel, since g_F m_F is +1/2 for both. The resonance moves by 2.8 Hz/mG near zero field and is stationary at the clock field of 3.23 G. The stretched pair |1,+1⟩, |2,+1⟩ moves by 1.40 kHz/mG and the pair |1,+1⟩, |2,+2⟩ of Fig. 7 by 2.10 kHz/mG. Both are at least five hundred times faster. The same tones drive the second Λ system of |1,0⟩ and |2,+2⟩, which moves by 1.40 kHz/mG and sets the field tolerance near zero field ([chapter 6](../chapters/06_second_dark_state/README.md)).

A memory on this pair uses |1,−1⟩ as its initial state, where the cooling leaves <!--v:use_home-->98<!--/v--> percent of the atoms ([applications](APPLICATIONS.md#optical-memory)).

## Magnetic field direction

Light inside the hollow core travels along z, with its electric field transverse to z. With the magnetic field along z each beam can be purely σ⁺ or purely σ⁻ (Fig. 1), and neither has a π component. The backward probe drives |1,−1⟩ → |2′,0⟩ with σ⁺ light, and the forward control drives |2,+1⟩ → |2′,0⟩ with σ⁻ light. A transverse component of the field tilts the quantization axis and gives each beam π and opposite-σ components. These open transitions out of the dark state ([Sect. T.17](../theory/d1_line.md#t17-light-along-the-fiber-and-its-selection-rules)). Chapters 6 and 7 compute the cooling against such a tilt, and [chapter 14](../chapters/14_polarization/README.md) with an opposite circular component in every beam.

Qiu et al. cooled ⁸⁷Rb in optical tweezers on the D2 line with a σ⁺ control and a π probe within F = 2 [Qiu 2026]. With the magnetic field along the fiber a π probe would need an electric field along the fiber, which the transverse mode lacks.

## Sign of the field

Reversing the field with the beams unchanged gives the same physics as keeping the field and exchanging σ⁺ and σ⁻ between the two beams. The energies of the sublevels obey

```math
E_{F,m}(-B_z) = E_{F,-m}(B_z),
```

so that the reversal acts on the two Λ systems differently.

The clock pair shifts by nearly the same amount in either field. Its two-photon frequency changes by only <!--v:clock_reversal-->0.33<!--/v--> kHz at the field of the optimum of chapter 7, B_z = <!--v:B_opt-->+59<!--/v--> mG. The two-photon resonance of the second Λ system lies <!--v:second_offset-->+82<!--/v--> kHz from that of the clock pair there. In the reversed field it lies at <!--v:second_reversed-->−82<!--/v--> kHz. The positive offset places the narrow resonances of both Λ systems on the red sideband, and the reversed field moves the second one away from it. With the four tones held, the reversal raises ⟨n⟩ after 10 ms from <!--v:n_forward-->5.2 × 10⁻³<!--/v--> to <!--v:n_reversed-->2.9 × 10⁻²<!--/v-->. The sign of the field is therefore part of the setting, fixed relative to the helicities of the two beams.

## Two field configurations

Without a pump the searches give two optima of the field along the fiber (Fig. 8). For one atom on the axis they lie at <!--v:low_B-->+59 mG<!--/v--> and <!--v:high_B-->+30.0 G<!--/v-->, with ⟨n⟩ after 10 ms of <!--v:low_n-->5.2 × 10⁻³<!--/v--> and <!--v:high_n-->8.2 × 10⁻³<!--/v-->.

![⟨n⟩ and the populations after 10 ms against the field at the two optima of chapter 7](../chapters/07_f1_interference/images/fig8_two_optima.png)

*__Fig. 8. The two optima of the field,__ from [chapter 7](../chapters/07_f1_interference/README.md#high-field-optimum) for one atom on the axis of the D1 line. (a, b) ⟨n⟩ and the population outside the clock pair after 10 ms against the field, with the other settings of each optimum held. The stars mark the two optima. (c) ⟨n⟩ against time at each optimum. (d) The populations of three other sublevels against time. (e, f) ⟨n⟩ after 10 ms against a common change of the two powers and against the two-photon detuning.*

Near zero field the second Λ system lies near two-photon resonance with the clock pair, so that it cools the atoms that decay into |1,0⟩ where they are. The field must be held to some ten milligauss in every direction. A quasi-static noise of <!--v:noise_axial7-->25<!--/v--> mG rms along the fiber doubles ⟨n⟩ of one atom on the axis, with the tones held. In the moving cloud an error of 20 mG changes ⟨n⟩ by at most <!--v:cloud_held-->12<!--/v--> percent ([chapter 11](../chapters/11_d2_line/README.md#tolerance-to-the-field)).

At high field the cooling light itself returns the atoms from |1,0⟩ and |1,+1⟩. Near the field at which

```math
\mu_B B = \hbar\Delta
```

the Zeeman shifts bring the probe within about Δ/3 of their transitions, while it stays Δ from that of the clock pair. Each return takes photons that heat the atom, so that ⟨n⟩ is higher than near zero field ([Sect. T.23](../theory/magnetic_field.md#t23-the-optimum-at-high-field)). The field may deviate by <!--v:hf_axial10-->0.6<!--/v--> G, <!--v:hf_rel10-->2<!--/v--> percent of its value, before ⟨n⟩ rises by 10 percent. In the moving cloud ⟨n⟩ at high field is <!--v:cloud_high_factor-->1.8<!--/v--> times that near zero field. The atoms lost are <!--v:cloud_high_lost-->5.9<!--/v--> percent, compared with <!--v:cloud_low_lost-->2.0<!--/v--> percent.

The optimum near zero field needs coils that cancel the background field, with a sensor in a feedback loop, or a magnetic shield. It gives the lower ⟨n⟩ below about <!--v:cross_axial-->17<!--/v--> mG rms of field noise along the fiber, or <!--v:cross_iso-->12<!--/v--> mG rms in each direction. The optimum at high field needs a solenoid whose current is stable to about a percent, switched on after the loading of the lattice.

With a pump the field can take other values. A σ⁻ pump on F = 1 → F′ = 1 empties |1,0⟩ and |1,+1⟩, which the second Λ system empties without it. The moving cloud then cools at 3.23 G, to ⟨n⟩ = <!--v:pump_clock-->(2.2 ± 0.1) × 10⁻²<!--/v--> on the D1 line, and an error of 1 G along the fiber changes ⟨n⟩ little ([chapter 12](../chapters/12_pump_laser/README.md#the-magnetic-field)). Coils hold this field and cancel the stray field across the fiber to about a tenth of a gauss ([chapter 13](../chapters/13_second_drive/README.md#tolerance-to-the-field)). The pump takes a second drive of the EOM or a further laser.

## The magnetic shield

![The mean axial occupation of four cooling schemes against an error of the field, and the time of the memory against the gradient of the field, with the fields measured in laboratories without and with a magnetic shield](../chapters/39_circular_lattice/images/fig6_shield.png)

*__Fig. 9. Field tolerances with and without a magnetic shield.__ (a) ⟨n⟩ of the moving clouds on the D2 line against an error of the field along the fiber. (b) The time up to which 90 percent of a stored pulse come back against the gradient of the field, for clouds of three rms lengths. The gray areas are measured fields, and the numbers in brackets are the references of [chapter 39](../chapters/39_circular_lattice/README.md#the-field-without-and-with-a-shield).*

The cooling needs no shield. The clock pair with a pump tolerates an error of 1 G. The stretched pair tolerates <!--v:use_bear_stretched-->11<!--/v--> mG and the Raman pulses on |1,−1⟩ <!--v:use_bear_end-->27<!--/v--> mG before ⟨n⟩ doubles. In a laboratory without a shield feedback to coils has held the field within 0.5 mG (J. Li et al., [AVS Quantum Sci. **4**](https://doi.org/10.1116/5.0126745), 2022).

A memory needs a field that is even along the cloud. In the cloud of this study a gradient of <!--v:use_free_gradient-->1.5<!--/v--> mG/cm, reached in free space without a shield, leaves <!--v:use_t_held-->110<!--/v--> ms. A cloud of 10 mm rms length keeps a pulse for <!--v:use_t_long-->27<!--/v--> ms at 1 mG/cm. Longer storage in such a cloud takes a shield with a long solenoid, or microwave pulses that exchange both sublevels.

## Counter-propagating probe and control

The dark state depends on the position of the atom through the phase difference of the two fields,

```math
e^{i(k_p - k_c)z}.
```

Co-propagating beams have k_p − k_c ≈ 0, so that the dark state does not couple to the motion and the light only heats. Counter-propagating beams give k_p − k_c ≈ 2k and the effective Lamb–Dicke parameter 2η that the cooling needs ([Sect. T.8](../theory/motion.md#t8-the-coupling-of-the-dark-state-to-the-motion)).

## Control and probe power allocation

The strong control drives |2,+1⟩ → |2′,0⟩ and the weak probe |1,−1⟩ → |2′,0⟩. The dark state is therefore mostly |1,−1⟩. The transition of the control has the dipole factor 1/4 against 1/12 for that of the probe, so that the same Rabi frequency needs a third of the power. The control is also the carrier of the forward beam, which has the full power, while the backward beam returns at most half of it. The other assignment, with settings of its own, is [an open question](OPEN_QUESTIONS.md#5-the-probe-and-the-control-swapped).

## Vertical fiber

The fiber stands vertically below the molasses, so that gravity acts along the lattice. It raises the minimum of each site by <!--v:gravity_site-->1.14<!--/v--> kHz above that of the site below, against a depth of <!--v:gravity_depth-->11.19<!--/v--> MHz. It shifts each minimum down by <!--v:gravity_sag-->2.7<!--/v--> pm, against a zero-point amplitude of <!--v:gravity_x0-->13.9<!--/v--> nm, and couples neighboring axial levels by <!--v:gravity_coupling-->30<!--/v--> Hz at an axial frequency of <!--v:gravity_nu-->301<!--/v--> kHz. The barrier toward the site below falls by <!--v:gravity_barrier-->5 × 10⁻⁵<!--/v--> of the depth. Gravity therefore leaves the cooling unchanged, and the model omits it.

The cooling does not depend on which beam travels downward, since each site is symmetric under z → −z. The choice rests on the power that reaches the atoms. The fiber has a power attenuation coefficient κ, and the atoms lie at a distance ℓ from the end where the forward beam is retro-reflected. With T_dp the efficiency of the double pass and of the coupling back into the fiber, the back-reflection of the model is

```math
R = T_\mathrm{dp}e^{-2\kappa\ell}.
```

It is highest with the retro-reflection at the end nearer the atoms. The transmission of the fiber in the vacuum chamber at 1064 nm fell from above 50 percent to about 20 percent within six months ([apparatus](APPARATUS.md#the-guided-mode)). The loss between the atoms and the retro-reflecting end remains to be measured with the cooling light.

## Back-reflection and the acousto-optic frequency shift

One laser, one fiber EOM and a retro-reflection through an AOM generate the tones of the scheme (Fig. 1). The forward beam carries the carrier of the EOM as the control and its +1 sideband as the F = 1 repumper. After a double pass through the AOM and a quarter-wave plate, a fraction R of it returns along −z shifted by f_A. Its carrier is then the F = 2 repumper and its +1 sideband the probe. With ν_L the frequency of the laser the four tones are

```math
\underbrace{\nu_\mathrm{L}}_{\text{control}},\quad \underbrace{\nu_\mathrm{L} + f_\mathrm{EOM}}_{\text{F = 1 repumper}} \quad (+z) \qquad \text{and} \qquad \underbrace{\nu_\mathrm{L} + f_A}_{\text{F = 2 repumper}},\quad \underbrace{\nu_\mathrm{L} + f_A + f_\mathrm{EOM}}_{\text{probe}} \quad (-z).
```

The tones are phase coherent, as the dark state requires, without a second laser locked to the first. No standing wave of the cooling light forms, since the AOM returns it at other frequencies and the quarter-wave plate with the opposite circular polarization. Otherwise each tone would form a standing wave of period 398 nm, and the intensity would differ from site to site of the lattice. One percent of the control, reflected at its own frequency, raises ⟨n⟩ of the design to build now by a factor of <!--v:cc_sw1_now-->3.8 ± 0.2<!--/v--> ([chapter 27](../chapters/27_dark_states/README.md#standing-wave-of-the-control)).

The tones are then tied together through f_EOM, f_A and R. Nearly every search gives the upper limit R = 0.5. R has not been measured in the apparatus ([limitations](LIMITATIONS.md#back-reflection)). The default optima of chapters 4 to 10 place the radio frequency of the AOM between <!--v:aom_rf_low-->450<!--/v--> and <!--v:aom_rf_high-->492<!--/v--> MHz. On the D2 line it lies near 134 MHz ([chapter 24](../chapters/24_tolerances/README.md#the-aom-of-the-returned-beam)).

Other optics separate the probe from the control before the fiber, and each beam then enters its own end. They free the powers and the detunings of the two beams and need separate repumpers. [Optics on the fiber axis](OPTICS.md) computes one such separation for an atom on the axis. [Chapter 32](../chapters/32_free_tones/README.md) gives every tone its own frequency and power in the moving cloud, and [chapter 33](../chapters/33_aom_light/README.md) makes this light with AOMs alone. On the D2 line the clock pair then reaches ⟨n⟩ = <!--v:free_d2_clock-->0.011<!--/v-->. Six further optics, each with a lock of its own, separate the two tones of one EOM:

- An EOM driven at the first zero of J₀, β ≈ 2.405, leaves no carrier on one branch of a split laser.
- A fiber Bragg grating after the EOM reflects the carrier toward one end of the fiber and transmits the sideband toward the other.
- A single-sideband modulator on one branch suppresses the carrier and the other sideband.
- An unbalanced Mach–Zehnder interferometer with a path difference of c/(2 f_EOM) sends the carrier and the first sidebands to different ports.
- A Fabry–Pérot cavity transmits the sideband and reflects the carrier.
- A second laser is injection locked to the sideband.

## Sign of the acousto-optic frequency shift

The probe is the upper sideband of the backward beam and the control the carrier of the forward beam. Two-photon resonance therefore requires

```math
f_\mathrm{EOM} + f_A \approx 6.83\ \mathrm{GHz}.
```

With f_A < 0 the backward carrier lies |f_A| below the control. As the F = 2 repumper it can then be tuned close to the transitions of F = 2 to F′ = 1, about 0.8 GHz below F′ = 2 on the D1 line. Being σ⁺, it is the only tone that empties |2,−2⟩. The control empties |2,−1⟩, |2,0⟩ and |2,+2⟩, and the probe |1,+1⟩. The sublevel |1,0⟩ is the dark state of the second Λ system and is cooled where it is. The F = 1 repumper lies far from every transition it can drive and repumps no atoms at the optimum. As the upper sideband of the forward beam it cannot be removed. It scatters from |1,−1⟩, the main component of the dark state, faster than any other tone ([chapter 7](../chapters/07_f1_interference/README.md#clock-state-light-shifts-and-scattering)). Without it the moving cloud of the design to build now would reach <!--v:free_lines-->0.013<!--/v-->, compared with <!--v:eq_d2_clock_eom_pure-->0.016<!--/v--> ([chapter 32](../chapters/32_free_tones/README.md#contribution-of-each-free-tone)).

With f_A > 0 the F = 2 repumper would lie above F′ = 2, far from every F = 2 transition, and no tone would empty |2,−2⟩. The searches of chapters 4 to 7 allow either sign and settle at f_A = <!--v:aom_low-->−0.89<!--/v--> to <!--v:aom_high-->−1.02<!--/v--> GHz for the three initial temperatures. This shift is a double pass in the order −1 of a modulator driven at <!--v:drive_low-->444<!--/v--> to <!--v:drive_high-->511<!--/v--> MHz. A quadruple pass would halve this frequency, to <!--v:drive4_low-->222<!--/v--> to <!--v:drive4_high-->255<!--/v--> MHz.

## Sidebands of the electro-optic modulator

From chapter 4 on the model keeps the carrier and the upper first-order sideband. An ideal phase modulation of index β puts into the order n the share

```math
\frac{P_n}{P} = J_n(\beta)^2
```

of the power. The omitted orders carry <!--v:sb_share-->2.7<!--/v--> percent of it at the optimum of chapter 7, with β = <!--v:sb_beta-->0.333<!--/v-->. Added as incoherent tones they change ⟨n⟩ after 10 ms by <!--v:sb_change-->+0.03<!--/v--> percent. A forward sideband n and a backward sideband n + 1 are two-photon resonant like the control and the probe. The largest of their Raman couplings is <!--v:sb_raman-->0.93<!--/v--> percent of that of the probe and the control. At the larger index of chapter 8 (β = <!--v:sb_beta8-->1.05<!--/v-->) the omitted orders carry <!--v:sb_share8-->24<!--/v--> percent of the power, and <!--v:sb_share9-->7<!--/v--> percent at that of chapters 9 and 10 (β = <!--v:sb_beta9-->0.53<!--/v-->). From [chapter 13](../chapters/13_second_drive/README.md) on the clouds keep these orders as tones.

## Transverse magnetic field

Light circularly polarized about the fiber axis drives every transition once the field is tilted. At the angle θ of the field from the axis its intensity divides as

```math
\sigma^+: \frac{(1 + \cos\theta)^2}{4}, \qquad \sigma^-: \frac{(1 - \cos\theta)^2}{4}, \qquad \pi: \frac{\sin^2\theta}{2}.
```

With the field across the fiber, light polarized along the field drives π transitions and light polarized across it drives σ⁺ and σ⁻ transitions in equal parts.

Three kinds of Λ systems are then possible. With π light on both legs |1,m⟩ and |2,m⟩ couple through |F′,m⟩, and the pair moves by ±1.40 kHz/mG for m = ±1. The field-insensitive pair |1,0⟩, |2,0⟩ is excluded, since its transitions through F′ = 1 and F′ = 2 vanish on one leg each. With π light on one leg and σ light on the other, |1,m⟩ and |2,m ± 1⟩ move by 0.70 or 2.10 kHz/mG. With both beams polarized across the field, the clock pair and its mirror |1,+1⟩, |2,−1⟩ are driven together through |F′,0⟩. Both stay insensitive to the field at first order, but neither is isolated as in the field along the fiber.

In every case several Λ systems share the excited sublevels. Such a scheme needs homogeneous transverse coils and a linear polarization of each beam held along or across the field at the atoms. [Chapter 17](../chapters/17_stretched_pair/README.md#the-angle-of-the-field) computes the second kind for the pair |1,+1⟩, |2,+2⟩ with the coherence of every sublevel. The chapters leave the other two kinds out.

## Stretched states

The excited sublevel |2′,+2⟩ is the only one that σ⁺ light reaches from |1,+1⟩, on either line. A Λ system through it leaves the main component of its dark state without excitation. Its probe drives |1,+1⟩, and its control one of two sublevels of F = 2. The direction of the field determines which. On the D1 line the three transitions have the dipole factors

```math
|1,+1\rangle: \tfrac12\ (\sigma^+), \qquad |2,+2\rangle: \tfrac13\ (\pi), \qquad |2,+1\rangle: \tfrac16\ (\sigma^+).
```

With the field near the fiber both beams are σ⁺ and the control drives |2,+1⟩. They pump every sublevel toward m = +2, and |2,+2⟩ collects the atoms. A tilt of the field by some ten degrees gives the control a π part, which empties |2,+2⟩. With the field across the fiber the control drives |2,+2⟩ with π light. Every beam along the fiber then has σ⁺ and σ⁻ parts of almost equal strength, and the atoms spread over more sublevels.

[Chapter 17](../chapters/17_stretched_pair/README.md) computes both. The pair near the fiber gives the lower ⟨n⟩, and on both lines its cloud cools faster and to a lower ⟨n⟩ than that of the clock pair. It needs a steady field. Its two-photon resonance moves by 1.40 kHz/mG, as that of the second Λ system of the clock scheme does (Fig. 7).

## References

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
