# Limitations of the cooling models

[← README](../README.md) · [Testing the simulation](TESTING.md) · [The measurement](MEASUREMENT.md) · [Index](INDEX.md)

The predictions rest mainly on the polarizations and the mode profiles of the light inside the fiber. They also depend on state preparation, the initial temperature distribution and the selection of bound atoms. The last sections describe the effects that every model omits and the weight of the approximations.

## Sources of residual heating

![By how much each source of residual heat raises the mean axial occupation, and what removes it](../images/limits.png)

*__Fig. 1. What raises ⟨n⟩ and what removes it.__ Each bar gives the factor of one source on ⟨n⟩ after 10 ms, for one atom on the axis of the fiber. The second bar compares the moving cloud of chapter 10 with this atom. The brown bar compares the D2 line with the D1 line near zero field.*

One atom on the axis of the D1 line cools from ⟨n⟩ = <!--v:concept_nstart-->1.68<!--/v--> to <!--v:concept_n10-->5.2 × 10⁻³<!--/v--> in 10 ms and reaches a stationary <!--v:heat_nss-->4.5 × 10⁻³<!--/v--> ([chapter 7](../chapters/07_f1_interference/README.md)). A three-level atom at the same detuning of <!--v:heat_delta-->45.4<!--/v--> MHz has the EIT limit (Γ/4Δ)² = <!--v:heat_floor-->1.0 × 10⁻³<!--/v--> ([Sect. T.11](../theory/cooling_rates.md#t11-cooling-condition-and-cooling-limit)).

### Levels near F′ = 2

On the D2 line the levels F′ = 1 and F′ = 3 lie 157 and 267 MHz from F′ = 2, against 817 MHz on the D1 line. The cooling light excites the dark state through them ([chapter 11](../chapters/11_d2_line/README.md#single-levels-and-the-tensor-light-shift)). A stretched pair avoids them, and its D2 cloud is as cold as its D1 cloud ([chapter 17](../chapters/17_stretched_pair/README.md)).

### Atoms in |1,0⟩

After 10 ms <!--v:heat_out-->17<!--/v--> percent of the atoms on the axis are outside the clock pair, <!--v:heat_second-->15<!--/v--> percent in the second Λ system of |1,0⟩ and |2,+2⟩. The stationary state still has <!--v:heat_out_ss-->13<!--/v--> and <!--v:heat_second_ss-->12<!--/v--> percent, so that a longer cooling does not empty |1,0⟩. A σ⁻ pump on F = 1 → F′ = 1 empties |1,0⟩ and |1,+1⟩ and leaves |1,−1⟩ dark. On the axis it lowers ⟨n⟩ by a factor of <!--v:op_gain_present-->3.0<!--/v--> ([optics](OPTICS.md#cooling-at-each-optimum)).

In the moving cloud of the D1 line <!--v:c10_clock-->86<!--/v--> percent of the trapped atoms end in the clock pair without a pump. The pump changes ⟨n⟩ there near zero field by only <!--v:pump_laser_zero_d1_change-->−7 ± 5<!--/v--> percent. Its use there is the clock field. With a pump laser at 780 nm the cloud reaches <!--v:pump_laser_clock_d1-->(2.1 ± 0.1) × 10⁻²<!--/v--> at 3.23 G, and with a second tone on the EOM <!--v:pump_tone_clock_d1-->(2.2 ± 0.1) × 10⁻²<!--/v-->. At <!--v:hf_B-->+30.0 G<!--/v--> the cooling light itself repumps these atoms, and |1,0⟩ holds <!--v:hf_10-->0.38<!--/v--> percent after 10 ms. On the axis ⟨n⟩ is then <!--v:hf_factor-->1.58<!--/v--> times that of the optimum near zero field, since each repumping cycle scatters photons that heat ([Sect. T.23](../theory/magnetic_field.md#t23-the-optimum-at-high-field)).

### Path through F′ = 1

No superposition of the clock states is dark on the paths through both F′ = 1 and F′ = 2 ([Sect. T.26](../theory/four_paths.md#t26-no-exact-dark-state)). Only the detuning Δ acts on it. The weight of the path grows with Δ while the EIT limit of a three-level atom falls:

```math
\frac{\Delta}{\Delta + \omega'_{\mathrm{hfs}}} \qquad \text{and} \qquad \left(\frac{\Gamma}{4\Delta}\right)^2
```

Their balance with the cooling rate keeps the optimal Δ/2π at tens of megahertz. At the optimum of chapter 7 this path and the emptying of |2,+1⟩ keep the excitation by the probe above <!--v:concept_low-->4.8 × 10⁻⁵<!--/v--> S₀, its value at <!--v:concept_low_kHz-->+5.1<!--/v--> kHz. Here S₀ = Ω_p²/Γ is the resonant scattering rate of the probe alone ([the two Λ systems](../chapters/07_f1_interference/README.md#the-two-paths-of-each-λ-system)).

### Light across the core

In the thermal cloud of chapter 10 ⟨n⟩ after 10 ms is <!--v:cloud_factor-->3.4<!--/v--> times that on the axis. The cloud differs from the axis in its start, its motion and the light across the core. A second tone on the AOM follows the light shift across the core and gains nothing ([chapter 18](../chapters/18_initial_temperature/README.md)). Beams with flat profiles would make it uniform ([open question 7](OPEN_QUESTIONS.md#7-cooling-beams-with-a-flat-profile)).

### Field noise

The field moves the two-photon resonance of the second Λ system by 1.40 kHz/mG against that of the clock pair. With the tones held, a quasi-static noise of <!--v:noise_axial-->25<!--/v--> mG rms along the fiber doubles ⟨n⟩ on the axis ([chapter 7](../chapters/07_f1_interference/README.md#magnetic-field-robustness)). An error of 20 mG changes ⟨n⟩ of the moving cloud by at most <!--v:cloud_held-->12<!--/v--> percent. A shield, a pump at the clock field or the optimum at high field relaxes this demand. For one atom on the axis without a pump the high field gives the lower ⟨n⟩ above about <!--v:hf_cross-->12 mG rms in each of the three directions<!--/v--> ([measurements](MEASUREMENT.md#low-field-and-high-field-operating-points)).

### Scattering of the dark state

The main component of the dark state is |1,−1⟩, which the tones excite at 53 s⁻¹. Of this rate 28 s⁻¹ comes from the F = 1 repumper, a sideband that the EOM adds above the control and that repumps nothing at the optimum ([chapter 7](../chapters/07_f1_interference/README.md#clock-state-light-shifts-and-scattering)). Separating the probe and the control before the fiber removes this sideband. On the axis these split beams lower ⟨n⟩ by <!--v:op_split_gain-->6.5<!--/v--> percent, to <!--v:op_split_n10-->4.8 × 10⁻³<!--/v--> ([optics](OPTICS.md#cooling-at-each-optimum)).

## Main assumptions

### The mode radius, the lattice and the start

Fig. 2 changes one number of the apparatus or of the start at a time. It does so in the four clouds that one laser with one EOM and one AOM can cool. The tones are set again on the light shifts and the axial frequency of each case, as a calibration in the laboratory would. Another back-reflection R keeps the probe ratio as well, through the index of the EOM. [Chapter 24](../chapters/24_tolerances/README.md#the-apparatus-that-is-not-measured) changes these numbers together.

![The change of the mean axial occupation and the atoms lost when one assumption changes, for four clouds](../images/cloud_cases.png)

*__Fig. 2. The weight of each assumption on four clouds.__ ⟨n⟩ between 7 and 10 ms over its value for the design, when one assumption changes, with the atoms lost in the 10 ms of cooling at the right. (a and c) The second tone on the EOM at the clock field. (b) The D2 line at high field. (d) The D1 line near zero field.*

With the second tone on the D2 line, half of the returned light raises ⟨n⟩ by <!--v:tone_R25_d2-->85 ± 10<!--/v--> percent and a fifth of it by <!--v:tone_R10_d2-->262 ± 18<!--/v--> percent. The laser then needs a larger index of the EOM for the same probe, and the F = 2 repumper weakens. Over the four clouds half of the returned light raises ⟨n⟩ by <!--v:R25_range-->19 to 85<!--/v--> percent. The other settings are those found at R = 0.5. A new search at each R recovers a part of the rise ([chapter 16](../chapters/16_light_powers/README.md#the-returned-light)).

The mode of the fiber was measured at <!--v:guided_radius-->18.7 ± 0.8<!--/v--> µm for 1064 nm ([apparatus](APPARATUS.md#the-guided-mode)), and the clouds take 19 µm for all the light. At 780 to 795 nm the radius is expected within two percent of that value, since the wall of the core sets it ([chapter 25](../chapters/25_lp02_lattice/README.md#the-modes-of-the-core)). A radius of 17 or 21 µm changes ⟨n⟩ by at most <!--v:tone_radius-->57<!--/v--> percent with the second tone and <!--v:case_radius-->16<!--/v--> percent without a pump.

The temperature of the start decides the losses. They are <!--v:lost_cold-->0.2 to 1.1<!--/v--> percent of the atoms at 100/15 µK and <!--v:lost_hot-->7.4 to 11.5<!--/v--> percent at 400/60 µK. At the same settings ⟨n⟩ of the others changes by up to <!--v:all_start-->68<!--/v--> percent.

### A start at 400/60 µK

The temperature of the cloud after its transport is the least known of these numbers. [Chapter 18](../chapters/18_initial_temperature/README.md) starts five clouds from half and from twice the default temperatures, each with settings optimized again.

![The mean occupation of five clouds from three initial temperatures, and the atoms of the core that end in the axial ground level](../chapters/18_initial_temperature/images/fig1_starts.png)

*__[Chapter 18](../chapters/18_initial_temperature/README.md), Fig. 18.1. Five clouds from three initial temperatures.__ (a) ⟨n⟩ between 7 and 10 ms and (b) the atoms of the core that end trapped in the axial ground level.*

The atoms that stay trapped cool almost as well. ⟨n⟩ of the design to build now goes from <!--v:hot_now0-->0.027<!--/v--> to <!--v:hot_now-->0.028<!--/v-->. The loss lies in the number of atoms. At 400/60 µK <!--v:hot_ground-->27<!--/v--> percent of the atoms in the core end trapped in the axial ground level, against <!--v:hot_ground0-->49<!--/v--> percent at 200/30 µK. Fewer of them start below the depth of the trap.

### The hottest atoms of the start

The clouds of the later chapters keep the lowest 16 axial levels, in which 99 percent of the atoms start. The atoms of the higher levels lie far from the axis, where the light of EIT cooling is weak. They would raise ⟨n⟩ of the clock pair with one EOM to <!--v:hot_clock_all-->0.0174 ± 0.0004<!--/v-->, and that of the stretched pair of the D1 line from <!--v:hot_d1s_from-->0.0064<!--/v--> to <!--v:hot_d1s_all-->0.015<!--/v--> ([chapter 14](../chapters/14_polarization/VALIDATION.md#f-the-axial-levels)).

### Back-reflection

The backward beam returns the fraction R of the forward power. Every optimum of the D1 line from chapter 4 on sits at the largest value allowed, R = <!--v:R_max-->0.5<!--/v-->. It is the product of two passes of the AOM at 85 percent and a coupling of 70 percent back into the core:

```math
R = 0.85 \times 0.85 \times 0.70 = 0.51
```

None of the three has been measured with the cooling light. The fiber in the vacuum chamber transmitted about 20 percent of the 1064 nm light at the last measurement, both couplings included. If one coupling caused all of this loss, R would be 0.14. [Chapter 16](../chapters/16_light_powers/README.md) follows the clouds down to R = 0.08. On the D1 line the light of one EOM takes an AOM near 480 MHz for the clock pair in pure light and one near 750 MHz in impure light. Such an AOM diffracts less light than one for 110 MHz, and the values of this line with one EOM do not include the loss. A probe separated from the control before the fiber needs no back-reflection ([planned](../chapters/32_free_tones/README.md)).

The returned light must not contain the frequency of the control. A window that sends one percent of the control back at its own frequency makes a standing wave and raises ⟨n⟩ of the design to build now to <!--v:sw_1-->0.063<!--/v-->. A tenth of a percent gives <!--v:sw_01-->0.028<!--/v--> ([chapter 27](../chapters/27_dark_states/README.md#a-standing-wave-of-the-control)).

### Polarization purity

Chapters 1 to 13 take each cooling beam as purely σ⁺ or σ⁻ about the field. A share of the opposite polarization in the probe drives |1,−1⟩ → |2′,−2⟩ out of the dark state, as a field across the fiber does. In the pump it drives |1,−1⟩ → |1′,0⟩.

![⟨n⟩ of every configuration against the extinction ratio](../chapters/14_polarization/images/fig3_configurations.png)

*__[Chapter 14](../chapters/14_polarization/README.md), Fig. 14.3. The clouds of chapters 11 to 13 against the purity of the light.__ ⟨n⟩ between 7 and 10 ms. The points at the right end hold pure light. Filled markers are the clouds with a pump, at the power that is best at each ratio.*

At an extinction ratio of 20 dB in every tone ⟨n⟩ of the design to build now rises by <!--v:pol_rise_d2_tone_20-->58 percent<!--/v-->, to <!--v:pol_n_d2_tone_20-->0.041<!--/v-->. With the settings that are best at this purity it rises by <!--v:pol_design_20-->33 percent<!--/v-->, and in [a field of 25 G](../chapters/14_polarization/README.md#the-field-as-a-remedy) it ends at <!--v:fair_dB20_ch-->0.015<!--/v-->. The cloud of the D1 line without a pump rises by <!--v:pol_rise_d1_20-->a factor of 3.3<!--/v-->. Near zero field the opposite component of the probe forms a further Λ system with the control, whose narrow resonance empties |1,−1⟩. In the stretched pair of the D2 line the opposite component of the control makes |1,0⟩ dark ([chapter 27](../chapters/27_dark_states/README.md#the-second-dark-state-of-the-stretched-pair)). The purity inside the fiber is not measured, and its birefringence may change the polarization along the way ([measurements](MEASUREMENT.md#polarization-purity)).

The two lattice beams are linearly polarized and parallel, so that their light has no vector light shift. A Stokes parameter S₃/S₀ = 0.01 would act on the ground sublevels like a field of <!--v:vector_mG-->1.7<!--/v--> mG along the axis and shift the second Λ system by <!--v:vector_kHz-->2.3<!--/v--> kHz. At the clock field with a pump its effect is small ([chapter 13](../chapters/13_second_drive/README.md#tolerance-to-the-field)). For the stretched pair the coils can cancel its mean ([chapter 29](../chapters/29_field_noise/README.md#a-circular-part-of-the-lattice-light)). It also moves the Raman line that reads ⟨n⟩ with the light of the lattice ([chapter 45](../chapters/45_lattice_light/README.md#elliptical-lattice-light)).

### Mode profiles

Every beam has the profile J₀² of the fundamental mode, with w = 19 µm and centered on the axis. Light in the LP₀₂ mode changes this profile along the fiber, with a period of <!--v:md_beat-->2<!--/v--> mm. One percent in every beam raises ⟨n⟩ of the design to build now by <!--v:md_rise1-->42<!--/v--> percent, to <!--v:md_n1-->0.038<!--/v--> ([chapter 19](../chapters/19_guided_mode/README.md)). The photographs of the guided light need at least <!--v:md_low-->0.8<!--/v--> and <!--v:md_high-->1.3<!--/v--> percent. By [the launch of the two cooling beams](../chapters/19_guided_mode/README.md#the-launch-of-the-two-cooling-beams) this share brings the clock pair with one EOM to between <!--v:launch_sums_cn_low-->0.020<!--/v--> and <!--v:launch_sums_cn_high-->0.094<!--/v-->. An iris in front of each launch lens removes most of this in the model ([chapter 47](../chapters/47_launch/README.md)). The spread of the axial trap frequency over the atoms tests the profile ([measurements](MEASUREMENT.md#guided-mode)).

## Cloud selection in chapters 8 to 10

![The atoms that the model follows, across the core and for three initial temperatures](../images/atoms.png)

*__Fig. 3. Which atoms the model follows.__ (a) The thermal distribution at 200/30 µK across the core. (b) The share of each group at the three initial temperatures. The numbers are in percent.*

The model follows the bound atoms whose radial orbits stay inside the cut (Fig. 3). There the local depth is a tenth of that on the axis. At 200/30 µK they are <!--v:c9_kept-->51.7<!--/v--> percent of the thermal distribution in the core. Another <!--v:c9_unbound-->42.5<!--/v--> percent lie above the depth of the trap and are never held. The rest are bound atoms in the shallow edge of the core, where the cooling is weakest. An experiment would also detect them. With the cut at the wall the model would follow <!--v:c9_cut_kept-->57.4<!--/v--> percent, and ⟨n⟩ after 10 ms of chapter 9 <!--v:c9_cut_effect-->rises by 10 percent<!--/v--> ([validation](../chapters/09_radial_motion/VALIDATION.md#the-model)).

Chapter 10 follows each of these atoms wherever its orbit goes. It counts an atom as lost when it reaches the wall of the core or when a recoil lifts it above the bound axial levels of its site. An atom is also lost when it enters a site that binds fewer levels than it occupies. After 10 ms <!--v:c10_lost-->2.1<!--/v--> percent of the atoms are lost. Most of them are the hottest atoms of the start. The wall takes <!--v:c10_wall-->0.66<!--/v--> percent of the atoms, mostly after the transverse recoil of their photons has raised their radial energy. In a paired run <!--v:c10_wall_with-->0.61<!--/v--> percent reach it with this recoil and <!--v:c10_wall_free-->0.010<!--/v--> percent without it. A lost atom is only counted, and ⟨n⟩ is the mean over the atoms still trapped.

## Initial state preparation

### The internal state

Every atom starts in |1,−1⟩, one state of the clock pair, as after a complete optical pumping. The model does not include this pumping. The cooling tones pump an atom from the other sublevels themselves. An atom on the axis that starts spread evenly over F = 1, F = 2 or all eight sublevels ends with ⟨n⟩ higher by <!--v:start_F1-->+10<!--/v-->, <!--v:start_F2-->+8<!--/v--> and <!--v:start_all-->+9<!--/v--> percent ([chapter 7](../chapters/07_f1_interference/README.md#initial-internal-state)). In the moving clouds the change is at most <!--v:all_state-->18<!--/v--> percent (Fig. 2).

### The temperatures

The atoms start in thermal distributions at a default of 200 µK radially and 30 µK axially. The temperature after the transport is not measured. Trajectories from the molasses into the core give about <!--v:tr_r-->100<!--/v--> and <!--v:tr_z-->17<!--/v--> µK ([chapter 20](../chapters/20_transport/README.md)). The default is conservative if the lattice [moves fast](../chapters/20_transport/README.md#a-stray-reflection-of-a-lattice-beam).

## Effects omitted from the cooling models

![The rates in the trap, from the axial oscillation to the heating by the photons of the lattice](../images/rates.png)

*__Fig. 4. Rates in the trap.__ The motion and the cooling (circles) and the omitted processes that scatter, heat or collide (squares). The cooling rates are the inverse of the time in which ⟨n⟩ falls to 1/e of its start above its final value. A process left of the dashed line acts less than once in the 10 ms of cooling.*

### Technical heating

Fluctuations of the lattice intensity at twice the axial frequency heat the axial motion [1]. The energy grows at the rate

```math
\Gamma_{\mathrm{heat}} = \pi^2 \nu^2 S(2\nu)
```

Here ν = ω_z/2π and S is the one-sided spectrum of the relative intensity noise. At −115 dB/Hz near 600 kHz this adds about 1.4 quanta per second in the axial ground level, which the cooling must remove ([thermometry](../chapters/15_raman_thermometry/APPENDIX.md#a-lattice-noise-and-parametric-heating)).

### The excited state

The lattice repels the excited state. The model includes its light shift and moves the excited atom in the potential of the ground state. [Chapter 21](../chapters/21_anti_trapping/README.md) gives it a potential of its own, which changes ⟨n⟩ of the design to build now by <!--v:an_design-->+3 ± 3<!--/v--> percent and that of three other clouds by at most <!--v:an_most-->14<!--/v--> percent. The clouds of the D2 line include the interference between the paths through its excited sublevels ([chapter 13](../chapters/13_second_drive/README.md#interference-of-the-scattering-paths)). On the D1 line it changes ⟨n⟩ by a tenth or less and is left out.

### The field

The field is constant during the 10 ms of cooling, as for drifts and slow noise. [Chapter 29](../chapters/29_field_noise/README.md) alone follows the clouds in a field that oscillates and in a flat noise. In a tilted field the model rotates the polarizations of the tones but keeps the emission pattern of the decay about the fiber axis. The tolerances to a transverse field are therefore estimates. Whether the tones follow the field or keep their laboratory frequencies changes ⟨n⟩ by at most <!--v:held_max-->1.0<!--/v--> percent within ±30 mG of the optimum.

### The motion across the core

The axial state of a moving atom keeps the amplitude of each level as the depth of its site changes. This assumes an adiabatic change between two emissions. The radial and axial motions are coupled only through the local depth of the site ([chapter 9](../chapters/09_radial_motion/README.md)).

### The spectrum of the EOM

Added as tones, the further lines of the EOM change ⟨n⟩ on the axis by <!--v:op_tol_orders-->less than 0.05<!--/v--> percent ([optics](OPTICS.md#tolerances)).

## Small omitted effects

An atom scatters <!--v:lattice_photons-->0.02<!--/v--> photons of the lattice in 10 ms ([chapter 28](../chapters/28_lattice_map/README.md#the-photons-of-the-lattice)). Tunneling between sites stays below <!--v:tunneling-->10⁻¹⁴<!--/v--> Hz. The tensor light shift of the ground level is at most <!--v:tensor_Hz-->6<!--/v--> Hz. The radial force of the cooling light is <!--v:light_force-->2.4 × 10⁻⁴<!--/v--> of that of the lattice on an atom in |1,−1⟩ ([`tools/estimates.py`](../tools/estimates.py)).

## Approximations and initial temperatures

![The weight of four approximations of the model for the three initial temperatures](../images/approximations.png)

*__Fig. 5. The weight of the approximations for the three initial temperatures.__ (a) The parameter of the Lamb–Dicke expansion, which must be small for the closed forms of the theory. (b) The thermal ⟨n⟩ of the harmonic oscillator of chapter 1 and of the lattice site. (c) The thermal population of the highest bound level relative to the lowest one, and the atoms lost in 10 ms at the optimum of chapter 7. At 100/15 µK the loss is below 10⁻⁹. (d) The rms radius of the cloud against the core.*

The approximations weigh differently for the three initial temperatures, since a hotter cloud fills higher levels and spreads further from the axis.

### The axial motion

The master equation does not expand in η, so that Fig. 5a concerns the closed forms alone. Chapter 1 keeps harmonic levels up to the trap depth. From chapter 2 on the 46 lowest bound states of the site replace them. In every chapter the thermal state is restricted to the bound levels. An atom recoiled above them counts as lost, and ⟨n⟩ refers to the atoms still trapped.

### The radial motion

Chapters 1 to 7 place the atoms on the fiber axis. The clouds from chapter 8 on fill the core, and from chapter 10 on each atom moves across it on a classical orbit. Clouds in Raman pulses whose whole motion is a wave function in three dimensions reach the same ⟨n⟩ within the errors ([chapter 36](../chapters/36_raman_cooling/README.md#tests-of-the-model)). In EIT cooling such clouds end at <!--v:wave_ratio-->0.99 ± 0.05<!--/v--> times the value of the orbits, over <!--v:wave_cases-->39<!--/v--> sets of settings ([chapter 14](../chapters/14_polarization/VALIDATION.md#d-the-motion-across-the-core-as-a-wave-function)). The radial motion is not cooled in any chapter.

### Independent atoms

The chapters up to 22 compute one atom at a time, without collisions. Their results hold for a dilute filling of the lattice, up to about a thousand atoms in a cloud of 1.1 mm rms length. [Chapter 23](../chapters/23_density/README.md) puts several atoms in a site and follows the probe through the cloud. With 10⁴ atoms each has <!--v:dn_partners-->1.4<!--/v--> partners on average, and the collisions raise ⟨n⟩ of the design to build now to <!--v:dn_tone-->0.041<!--/v-->. The model leaves out light-assisted collisions and [the light that the atoms exchange](OPEN_QUESTIONS.md#4-light-that-the-atoms-exchange).

### One setting for every initial temperature

The optimum of chapter 7 was found at 200/30 µK. There an atom on the axis that starts from ⟨n⟩ = <!--v:transfer_nc-->0.63<!--/v--> or <!--v:transfer_nh-->3.97<!--/v--> still reaches <!--v:transfer_c-->4.8 × 10⁻³<!--/v--> or <!--v:transfer_h-->6.3 × 10⁻³<!--/v--> after 10 ms ([Design choices](DESIGN.md#cooling-scheme)).

## References

1. T. A. Savard, K. M. O'Hara, and J. E. Thomas, Phys. Rev. A **56**, R1095 (1997).
