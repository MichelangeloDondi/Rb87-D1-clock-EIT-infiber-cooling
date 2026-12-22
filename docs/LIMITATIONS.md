# Limitations of the cooling models

[← README](../README.md) · [Approximations](APPROXIMATIONS.md) · [Measurements](MEASUREMENT.md) · [Index](INDEX.md)

The predictions rest mainly on the polarizations and the mode profiles of the light inside the fiber. They also depend on state preparation, the initial temperature distribution and the selection of bound atoms. The last sections list the effects that every model omits.

## Main assumptions

| Assumption | What the model takes, what depends on it and how it is tested |
|---|---|
| **Polarization purity** | Each cooling beam is purely σ⁺ or σ⁻ about the field: the backward probe σ⁺ and the forward control σ⁻. A share of the opposite polarization in the probe would drive \|1,−1⟩ → \|2′,−2⟩ out of the dark state, as a field across the fiber does. [The planned chapter on elliptical polarization](planned/23_elliptical_polarization.md) compares these pure polarizations with an extinction ratio of 10 dB in each beam. The two lattice beams are taken as linearly polarized and parallel, transverse to the axis. Their light then has no vector light shift. A circular share would add one, which acts on the ground sublevels like a field along the axis. A Stokes parameter S₃/S₀ = 0.01 acts like <!--v:vector_mG-->1.7<!--/v--> mG at an antinode on the axis and shifts the second Λ system by <!--v:vector_kHz-->2.3<!--/v--> kHz. This shift follows the intensity across the core, so that coils do not cancel it for every atom. Its cost is that of such an error of the field ([chapter 11](../chapters/11_d2_line/README.md#tolerance-to-the-field)), and it is small at the clock field with a pump ([chapter 13](../chapters/13_second_drive/README.md#tolerance-to-the-field)). The second Λ system moves against the clock pair by 1.40 kHz/mG in such a field ([chapter 7](../chapters/07_f1_interference/README.md#magnetic-field-robustness)). Lattice polarizations at an angle would also lower the contrast of the lattice. The [Raman thermometry](THERMOMETRY.md) drives \|1,−1⟩ → \|2,−1⟩ through the vector part of the two-photon coupling, which depends on the polarizations of both Raman beams |
| **Mode profiles** | Every chapter gives every beam the fundamental mode, the profile J₀² with w = 19 µm centered on the axis. The two cooling beams set the Rabi frequencies across the core and with them the cooling of an atom off the axis (chapters 8 to 10). The Raman beams of the thermometry follow the same profile. The two lattice beams interfere with full contrast in every site, which sets its depth and its axial trap frequency. Light in higher-order modes of either lattice beam would beat with the fundamental along the fiber and change the depth and the contrast from site to site. Images of the test fiber fit a Gaussian and a flat-topped hexagon ([apparatus](APPARATUS.md#transverse-intensity-profile)). The spread of the axial trap frequency over the atoms tests the profile ([Measurements](MEASUREMENT.md)). The planned chapters on the [measured mode](planned/19_measured_mode.md) and on flat profiles take other profiles |

## Initial state preparation

* **The internal state.** Every atom starts in \|1,−1⟩. This is one state of the clock pair, as after a complete optical pumping. The model does not include this pumping. The cooling tones pump an atom from the other sublevels themselves. The table gives the change of ⟨n⟩ after 10 ms when the atom starts instead without coherence and with equal populations over the sublevels named.

| Atoms | Over F = 1 | Over F = 2 | Over all eight ground sublevels |
|---|---|---|---|
| An atom on the fiber axis at the optimum of chapter 7 ([Initial internal state of chapter 7](../chapters/07_f1_interference/README.md#initial-internal-state)) | <!--v:start_F1-->+10<!--/v--> percent | <!--v:start_F2-->+8<!--/v--> percent | <!--v:start_all-->+9<!--/v--> percent |

At the optimum of chapter 8 the change is <!--v:start_cloud-->−1<!--/v--> percent. Each atom of the cloud stays at its radius there ([Initial internal state of chapter 8](../chapters/08_cloud/README.md#initial-internal-state)).

* **The temperatures.** The atoms start in thermal distributions at a default of 200 µK radially and 30 µK axially. The temperature of the atoms after their transport into the fiber is not measured, and its estimates are uncertain ([Apparatus](APPARATUS.md#optical-lattice-and-atom-loading)). Chapters 1 to 7 also start from 100/15 µK and 400/60 µK. The [planned chapter on the initial temperature](planned/17_initial_temperature.md) varies it in the cloud.

## Cloud selection in chapters 8 to 10

* **Which atoms.** Of the thermal distribution in the core, the atoms above the depth of the trap are never trapped. Of the bound atoms, the model follows those whose radial orbits stay inside the radius where the local depth falls to a tenth of its value on the axis. The bound atoms whose orbits reach beyond it are left out. They lie in the shallow edge of the core, where the cooling is weakest. Hence ⟨n⟩ describes the atoms of the inner core. An experiment would also detect those of the edge.

| Atoms | Share of the thermal distribution |
|---|---|
| Above the depth of the trap | <!--v:c9_unbound-->42.5<!--/v--> percent |
| Bound, with orbits inside the cut (followed by the model) | <!--v:c9_kept-->51.7<!--/v--> percent |
| Bound, with the cut moved to the wall of the core | <!--v:c9_cut_kept-->57.4<!--/v--> instead of <!--v:c9_cut_kept0-->51.7<!--/v--> percent |

With the cut at the wall ⟨n⟩ after 10 ms of chapter 9 <!--v:c9_cut_effect-->rises by 10 percent<!--/v--> ([Validation of chapter 9](../chapters/09_radial_motion/VALIDATION.md#the-model)).

* **The wall and the losses.** Chapter 10 follows each of these atoms wherever its orbit goes. It counts an atom as lost in three ways.
  1. On the wall of the core. After 10 ms <!--v:c10_wall-->0.66<!--/v--> percent of the atoms have reached it, mostly after the transverse recoil of their photons has raised their radial energy. In a paired run <!--v:c10_wall_with-->0.61<!--/v--> percent reach it with this recoil and <!--v:c10_wall_free-->0.010<!--/v--> percent without it. None do without this recoil and with the force of chapter 9, which holds the axial populations of the start.
  2. By a recoil above the bound axial levels of its site.
  3. On entering a site that binds fewer axial levels than the atom occupies. The population of the levels no longer bound is the probability of the loss.

  After 10 ms <!--v:c10_lost-->2.1<!--/v--> percent of the atoms are lost. Most of them are the hottest atoms of the start and are lost early. ⟨n⟩ is the mean over the atoms still trapped. A lost atom is only counted, and the model does not follow an escape.
* **Three descriptions.** Chapter 8 freezes each atom at its radius. Chapter 9 moves it and lets its ⟨n⟩ relax as that of an atom at rest at its present radius. Chapter 10 follows its whole state ([Frozen, orbit-averaged and trajectory models](CHAPTERS.md#frozen-orbit-averaged-and-trajectory-models)).

## Effects omitted from the cooling models

| Limitation | What the model does and what follows |
|---|---|
| **The excited state and its decay** | The lattice repels the excited state, whose polarizability at 1064 nm is negative. The model includes its light shift and moves the excited atom in the potential of the ground state. This leaves out two effects. A real excitation lasts about 1/Γ, and the atom moves in the excited-state potential during it. The larger effect acts through the narrow dressed state. Its light shift follows the excited-state potential along the axis within a site. It moves the resonance by about 3 kHz per axial quantum at the optimum of chapter 7. Each excited sublevel decays on its own, without the interference between the decays of \|2′⟩ and \|1′⟩ into the same ground sublevel ([Appendix A of chapter 7](../chapters/07_f1_interference/APPENDIX.md)) |
| **Technical heating** | The model has no technical heating. Fluctuations of the lattice intensity at twice the axial frequency heat the axial motion at the rate π²ν²S(2ν) times its energy. Here ν = ω_z/2π and S is the one-sided spectrum of the relative intensity noise [1]. At −115 dB/Hz near 600 kHz this adds about 1.5 quanta per second near the axial ground level, which the cooling must remove. [Sideband thermometry](THERMOMETRY.md#lattice-noise-and-parametric-heating) gives the levels of intensity and phase noise that raise the stationary ⟨n⟩ by a tenth. A beat between the fundamental and higher-order guided modes of the lattice would change the depth from site to site along the fiber |
| **A field across the fiber** | A transverse field tilts the quantization axis. The model rotates the polarizations of the tones about the field but keeps the emission pattern of π and σ decay about the fiber axis. The complete D1 decay of each excited state is isotropic either way. The recoil that goes with one decay branch is not, and it is correlated with the sublevel the atom reaches. The averages across the fiber of chapters 6 and 7 also compute 20 axial levels and scale them to 46 by their ratio at zero tilt. Their tolerances to a transverse field and to isotropic field noise are therefore model estimates. Each field node starts the atom in the named state of its own quantization axis, as a slow preparation that follows the field would |
| **The axial state of a moving atom** | In chapter 10 the depth of the site of an atom changes as it moves across the core. Its axial state keeps the amplitude of each level, carried to the level of the same index at the new depth. This assumes that the change is adiabatic between two emissions. The couplings that the change of depth induces between levels of equal parity are not computed |
| **The back-reflection** | Every optimum of the D1 line from chapter 4 on sits at the largest back-reflection allowed, R = <!--v:R_max-->0.5<!--/v-->. This rests on the efficiencies of the double pass and of the coupling back into the fiber ([Design choices](DESIGN.md#back-reflection-and-the-acousto-optic-frequency-shift)). At R = 0.25 and the same other settings ⟨n⟩ of the moving clouds rises by <!--v:R25_range-->14 to 59<!--/v--> percent ([below](#the-mode-radius-the-lattice-and-the-start)). The configurations that separate the probe and the control before the fiber need no back-reflection. [The planned chapter on these configurations](planned/24_separated_probe_control.md) compares them with the back-reflection |
| **Field noise** | The averages over the field noise of chapters 6 and 7 hold the field constant during each 10 ms of cooling. This describes drifts and noise slower than the cooling. Noise at the line frequency changes within one cooling and needs a field that varies in the master equation. Whether the tones follow the field or keep their laboratory frequencies changes ⟨n⟩ by at most <!--v:held_max-->1.0<!--/v--> percent within ±30 mG of the optimum. The same holds for its averages over a noise of up to 10 mG rms |
| **The searches** | Each search stops when no step lowers log⟨n⟩ by more than 10⁻⁴. Its tolerances place an optimum to a few tenths of a percent in ⟨n⟩ and its field to about 10 mG. This is less than the approximations above, so that the pages give ⟨n⟩ at an optimum to two significant figures. Each chapter begins its search at the optimum of the previous one. Chapters 6 and 7 also search from other starting points, which find the [second field configuration](DESIGN.md#two-field-configurations) |
| **The scans in two-photon detuning** | The tolerance panels of the optimum figure of each chapter move the two-photon detuning with the other search coordinates held. The optical powers therefore change by a few percent along the scan. Chapter 7 also shows the scan at fixed laboratory powers, which is steeper. The other chapters show only the first |

## The mode radius, the lattice and the start

The clouds of the study rest on numbers of the apparatus that are known only roughly. The two tables change one of them at a time. The tones are set again on the light shifts and the axial frequency of each case, as a calibration in the laboratory would. Another back-reflection R keeps the probe ratio as well, through the index of the EOM. A mode of 17 µm vanishes 23.3 µm from the axis, inside the core, and an atom beyond that distance counts as lost.

<!-- begin cloud_cases -->
| Case | depth | ω_z/2π | D1 line: ⟨n⟩, atoms lost | D2 line: ⟨n⟩, atoms lost |
|---|---|---|---|---|
| none | 0.54 mK | 301 kHz | (1.82 ± 0.16) × 10⁻², 2.3 percent | (6.71 ± 0.45) × 10⁻², 5.2 percent |
| mode radius 17 µm | 0.67 mK | 337 kHz | (1.68 ± 0.13) × 10⁻², 0.8 percent | (6.37 ± 0.39) × 10⁻², 3.1 percent |
| mode radius 21 µm | 0.44 mK | 273 kHz | (1.71 ± 0.13) × 10⁻², 3.5 percent | (5.52 ± 0.36) × 10⁻², 8.7 percent |
| lattice power × 0.8 | 0.43 mK | 269 kHz | (1.94 ± 0.17) × 10⁻², 3.2 percent | (6.46 ± 0.44) × 10⁻², 7.7 percent |
| lattice power × 1.25 | 0.67 mK | 337 kHz | (1.91 ± 0.20) × 10⁻², 0.9 percent | (5.93 ± 0.33) × 10⁻², 3.4 percent |
| back-reflection R = 0.25 | 0.54 mK | 301 kHz | (2.00 ± 0.16) × 10⁻², 2.1 percent | (7.84 ± 0.50) × 10⁻², 5.0 percent |
| back-reflection R = 0.1 | 0.54 mK | 301 kHz | (2.53 ± 0.17) × 10⁻², 2.0 percent | (10.80 ± 0.62) × 10⁻², 5.9 percent |
| start at 100/15 µK | 0.54 mK | 301 kHz | (1.78 ± 0.14) × 10⁻², 0.2 percent | (5.60 ± 0.34) × 10⁻², 1.3 percent |
| start at 400/60 µK | 0.54 mK | 301 kHz | (2.08 ± 0.17) × 10⁻², 7.4 percent | (6.87 ± 0.45) × 10⁻², 11.2 percent |
| start spread evenly over the eight sublevels | 0.54 mK | 301 kHz | (1.65 ± 0.12) × 10⁻², 2.1 percent | (6.30 ± 0.45) × 10⁻², 6.2 percent |
| start spread evenly over F = 2 | 0.54 mK | 301 kHz | (1.56 ± 0.12) × 10⁻², 2.3 percent | (6.13 ± 0.39) × 10⁻², 6.5 percent |
<!-- end cloud_cases -->

*Table. The clouds without a pump at the optimum of each line, the D1 line near zero field and the D2 line at high field.*

<!-- begin cloud_cases_tone -->
| Case | depth | ω_z/2π | D1 line: ⟨n⟩, atoms lost | D2 line: ⟨n⟩, atoms lost |
|---|---|---|---|---|
| none | 0.54 mK | 301 kHz | (2.14 ± 0.18) × 10⁻², 2.7 percent | (3.41 ± 0.19) × 10⁻², 3.5 percent |
| mode radius 17 µm | 0.67 mK | 337 kHz | (2.94 ± 0.32) × 10⁻², 1.4 percent | (4.66 ± 0.26) × 10⁻², 1.6 percent |
| mode radius 21 µm | 0.44 mK | 273 kHz | (2.19 ± 0.20) × 10⁻², 4.9 percent | (4.01 ± 0.29) × 10⁻², 6.8 percent |
| lattice power × 0.8 | 0.43 mK | 269 kHz | (2.19 ± 0.20) × 10⁻², 4.1 percent | (3.97 ± 0.23) × 10⁻², 5.1 percent |
| lattice power × 1.25 | 0.67 mK | 337 kHz | (2.41 ± 0.20) × 10⁻², 1.4 percent | (4.39 ± 0.22) × 10⁻², 1.7 percent |
| back-reflection R = 0.25 | 0.54 mK | 301 kHz | (2.96 ± 0.27) × 10⁻², 2.7 percent | (5.85 ± 0.28) × 10⁻², 3.3 percent |
| back-reflection R = 0.1 | 0.54 mK | 301 kHz | (4.37 ± 0.27) × 10⁻², 2.6 percent | (11.15 ± 0.45) × 10⁻², 5.2 percent |
| start at 100/15 µK | 0.54 mK | 301 kHz | (1.55 ± 0.13) × 10⁻², 0.4 percent | (4.28 ± 0.27) × 10⁻², 0.8 percent |
| start at 400/60 µK | 0.54 mK | 301 kHz | (3.52 ± 0.34) × 10⁻², 9.5 percent | (3.58 ± 0.23) × 10⁻², 8.7 percent |
| start spread evenly over the eight sublevels | 0.54 mK | 301 kHz | (2.67 ± 0.23) × 10⁻², 3.6 percent | (3.48 ± 0.20) × 10⁻², 3.8 percent |
| start spread evenly over F = 2 | 0.54 mK | 301 kHz | (2.56 ± 0.22) × 10⁻², 3.5 percent | (3.80 ± 0.27) × 10⁻², 4.1 percent |
<!-- end cloud_cases_tone -->

*Table. The clouds with the second tone on the EOM at the clock field ([chapter 13](../chapters/13_second_drive/README.md)).*

The mode radius of 19 µm holds for the light at 1064 nm and for the cooling light. The mode of the fiber was measured at <!--v:guided_radius-->18.7 ± 0.8<!--/v--> µm for 1064 nm ([Apparatus](APPARATUS.md#the-guided-mode)). At 780 to 795 nm it is expected to be close to that value, since the guided mode of a hollow core follows its diameter. The table gives the largest change of ⟨n⟩ in each group of cases. It is that of ⟨n⟩ averaged between 7 and 10 ms, which fluctuates less than the values above.

| Change of the apparatus or of the start | No pump, both lines | Second tone, both lines |
|---|---|---|
| mode radius of 17 or 21 µm | <!--v:case_radius-->13<!--/v--> percent | <!--v:tone_radius-->48<!--/v--> percent |
| lattice power × 0.8 or × 1.25 | <!--v:case_power-->26<!--/v--> percent | <!--v:tone_power-->22<!--/v--> percent |
| start at half or twice the temperatures | <!--v:case_start-->32<!--/v--> percent | <!--v:tone_start-->68<!--/v--> percent |
| another starting sublevel | <!--v:case_state-->9<!--/v--> percent | <!--v:tone_state-->18<!--/v--> percent |
| R = 0.25, on the D1 and the D2 line | <!--v:case_R25_d1-->+19<!--/v--> and <!--v:case_R25_d2-->+14<!--/v--> percent | <!--v:tone_R25_d1-->+30<!--/v--> and <!--v:tone_R25_d2-->+59<!--/v--> percent |
| R = 0.1, on the D1 and the D2 line | <!--v:case_R10_d1-->+60<!--/v--> and <!--v:case_R10_d2-->+52<!--/v--> percent | <!--v:tone_R10_d1-->+123<!--/v--> and <!--v:tone_R10_d2-->+205<!--/v--> percent |

The temperature of the start decides the losses. They are <!--v:lost_cold-->0.2 to 1.3<!--/v--> percent of the atoms at 100/15 µK and <!--v:lost_hot-->7.4 to 11.2<!--/v--> percent at 400/60 µK. With less returned light the laser needs a larger index of the EOM for the same probe, and the F = 2 repumper weakens. The other settings are those found at R = 0.5, so that a new search at each R would recover a part of the rise.

## Small omitted effects

The table gives the size of six effects that no chapter includes ([`tools/estimates.py`](../tools/estimates.py)).

<!-- begin estimates -->
| Effect | Size | In the 10 ms of cooling |
|---|---|---|
| Tunneling between sites | below 10⁻¹⁴ Hz for the lowest band where the site is a tenth as deep as on the axis | none |
| Collisions of two atoms in one site | one in 0.12 to 0.25 s | 4 to 8 percent of such atoms collide once |
| Absorption of the probe along the fiber | below 0.3 and 0.8 percent for 10000 atoms on the D1 and the D2 line | the dark state absorbs less still |
| Scattering of the lattice light | 0.02 photons per atom | 1.8 × 10⁻⁴ quanta |
| Tensor light shift of the ground level | at most 6 Hz | far below the width of the narrow resonance |
| Radial force of the cooling light | 2.4 × 10⁻⁴ of that of the lattice on an atom in \|1,−1⟩ | negligible |
<!-- end estimates -->

*Table. Estimates at the default trap, for one atom at an antinode on the axis where no other place is named.*

## References

1. T. A. Savard, K. M. O'Hara, and J. E. Thomas, Phys. Rev. A **56**, R1095 (1997).
