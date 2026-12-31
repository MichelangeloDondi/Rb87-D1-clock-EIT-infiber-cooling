# 27. Dark states and standing waves

<!-- begin nav -->
[← 26. Optically thick cloud](../26_optical_depth/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [28. Wavelength and power of the lattice →](../28_lattice_map/README.md)
<!-- end nav -->

An atom cools until it reaches the dark state of its pair in the axial ground level. Another state that the light excites weakly would keep the atom in its axial level. A reflection would turn the control into a standing wave, whose intensity differs from site to site. This chapter looks for both in the four clouds of the study.

In pure light each cloud has one dark state, and the light empties every other state. Impure light gives the stretched pair of the D2 line a second dark state, which |1,0⟩ and |2,+2⟩ form at every field. At the settings of [chapter 17](../17_stretched_pair/README.md) it raises ⟨n⟩ to <!--v:pair_20-->0.030<!--/v--> at an extinction ratio of 20 dB and to <!--v:pair_15-->0.11<!--/v--> at 15 dB. A further weak line empties it and lowers these values to <!--v:line_20-->0.023<!--/v--> and <!--v:line_15-->0.046<!--/v-->. The settings of [chapter 14](../14_polarization/README.md#optimized-light-at-each-purity) empty it without this line and leave ⟨n⟩ at <!--v:own_pair_20-->0.0071<!--/v--> and <!--v:own_pair_15-->0.0075<!--/v-->. A reflection of one percent of the control raises ⟨n⟩ of the design of [chapter 13](../13_second_drive/README.md) from <!--v:standing_0_d2_tone-->0.026<!--/v--> to <!--v:standing_1_d2_tone-->0.063<!--/v-->. At 0.1 percent no cloud changes by more than <!--v:most_0.1-->9<!--/v--> percent.

## The states of an atom at rest

![The rate at which the light excites each of the eight ground states across the core, for the clock pair and for the stretched pair on both lines](images/fig1_states.png)

*__Fig. 27.1. The eight ground states in the light of each cloud,__ at the settings of the clouds. The color names the sublevel with the largest share in the state. The open circles show |1,−1⟩ without the weak line that the stretched pair of the D2 line has.*

The light shifts the eight ground sublevels and mixes them. The effective Hamiltonian of an atom at rest has one slow eigenstate for each, with its own rate of excitation ([Appendix A](APPENDIX.md#a-the-states-of-an-atom-at-rest)). An atom keeps its quanta in a state until the light excites it. Fig. 27.1 shows these rates from the axis to the edge of the cloud.

The clock pair of the D2 line has one such state. Its light excites the dark state <!--v:dark_d2_tone-->2,100<!--/v--> times per second on the axis and every other state at least ten times faster (Fig. 27.1a). On the D1 line without a pump the next state is the dark state of the second Λ system, of |1,0⟩ and |2,+2⟩. The light excites it <!--v:next_d1-->700<!--/v--> to <!--v:next_most_d1-->1,500<!--/v--> times per second, and these atoms cool in it ([chapter 6](../06_second_dark_state/README.md)).

For the stretched pairs the slowest other state is |1,−1⟩. On the D1 line the light excites it at least <!--v:next_d1_stretched-->1,200<!--/v--> times per second, so that an atom leaves it within a millisecond. After 10 ms it holds <!--v:share_1m1-->0.1<!--/v--> percent of the atoms. On the D2 line this sublevel would be darker than the pair itself. Without the weak line an atom would stay there for up to <!--v:bare_ms-->10<!--/v--> ms, and the line empties it at least <!--v:empty_least-->5,100<!--/v--> times per second.

## Other pairs of tones

![The two-photon detunings of the other pairs of tones and sublevels for the four clouds](images/fig2_resonances.png)

*__Fig. 27.2. The other two-photon resonances.__ The detunings of all pairs of tones that couple two ground sublevels to one excited sublevel, on the axis. The scale is linear between −10 and 10 MHz.*

Two tones form a further dark state when their difference frequency matches the splitting of two sublevels. The modulators make six tones, so that there are many such pairs (Fig. 27.2). In the design of chapter 13 the pump line and the F = 2 repumper come closest, <!--v:near_d2_tone-->16<!--/v--> MHz from resonance on |1,−1⟩ and |2,−1⟩. For the stretched pairs this distance is <!--v:near_d2_stretched-->73<!--/v--> and <!--v:near_d1_stretched-->236<!--/v--> MHz. These distances are far above the light shifts, which stay below 1 MHz.

The shift f_A of the acousto-optic modulator sets the distances. A new choice of the detuning Δ or of f_A therefore needs this check, and the searches of the study leave out every setting within 5 MHz of such a resonance.

## The second dark state of the stretched pair

The two sublevels of the stretched pair, |1,+1⟩ and |2,+1⟩, are split like |1,0⟩ and |2,+2⟩. To first order in the field B both splittings are

```math
\nu_\mathrm{hfs} + \frac{\mu_B B}{h}, \qquad (27.1)
```

since the magnetic moments of the two pairs differ by the same amount. The control and the probe are therefore resonant with both pairs at every field. At 29 G only the quadratic Zeeman effect and the light shifts separate them, by <!--v:second_MHz-->0.14<!--/v--> MHz ([Appendix B](APPENDIX.md#b-the-splitting-of-the-two-pairs)).

![The rate of excitation of the second dark state against the distance from the axis, and the clouds of the stretched pair and of the clock pair in impure light](images/fig3_second.png)

*__Fig. 27.3. The stretched pair of the D2 line in impure light.__ (a) The rate at which the light excites the state that holds |1,0⟩, for the phase 0 of the opposite polarization. (b) ⟨n⟩ of the clouds against the extinction ratio, at the worse of two phases. The clock pair has the power of its pump that is best at each ratio.*

The probe takes |1,0⟩ to |F′,+1⟩, and only the σ⁻ part of the control takes |2,+2⟩ there. In pure light this part is too weak for a dark state. At 15 dB it slows the emptying of |1,0⟩ from <!--v:second_pure-->25,000<!--/v--> to <!--v:second_15_0_0-->3,200<!--/v--> excitations per second at 8 µm (Fig. 27.3a). The atoms then collect there, <!--v:share_20_0_0-->5.9<!--/v--> percent of them at 20 dB and <!--v:share_15_0_0-->20<!--/v--> percent at 15 dB.

The coherence causes this. With the same σ⁻ light taken as a rate and a light shift alone ⟨n⟩ at 15 dB falls from <!--v:pair_15-->0.11<!--/v--> to <!--v:test_15-->0.034<!--/v--> (Fig. 27.3b). It also depends on the phase of the opposite polarization, <!--v:impure_20_0_0-->0.030<!--/v--> at the phase 0 and <!--v:impure_20_180_0-->0.015<!--/v--> at π for 20 dB.

A further weak line on |1,0⟩ → |1′,+1⟩ empties this sublevel and leaves |1,+1⟩ dark. ⟨n⟩ is then <!--v:line_20-->0.023<!--/v--> at 20 dB, <!--v:line_15-->0.046<!--/v--> at 15 dB and <!--v:line_10-->0.14<!--/v--> at 10 dB. Without the line the last value is <!--v:pair_10-->0.54<!--/v-->. The clock pair has <!--v:clock_20-->0.041<!--/v-->, <!--v:clock_15-->0.061<!--/v--> and <!--v:clock_10-->0.14<!--/v--> there, with the power of its pump chosen at each ratio and its other settings held. The line needs one more frequency on the drive of the electro-optic modulator. In 50 G the weak line of the second drive lies on this transition itself. The pair then reaches <!--v:own_pair_10-->0.0085<!--/v--> at 10 dB, and the clock pair <!--v:own_clock_10-->0.053<!--/v--> with settings optimized alike ([chapter 14](../14_polarization/README.md#optimized-light-at-each-purity)).

The stretched pair of the D1 line does not need it. There impure light empties |1,0⟩ faster than pure light, at least <!--v:d1_15-->41,000<!--/v--> times per second at 8 µm and 15 dB against <!--v:d1_pure-->33,000<!--/v--> times.

## Standing wave of the control

![Atoms at rest against the phase of a standing wave of the control, and the clouds against the power that runs back](images/fig4_standing.png)

*__Fig. 27.4. Reflected light of the control.__ (a) ⟨n⟩ after 10 ms of an atom at rest, 8 µm from the axis, with <!--v:rest_share-->1<!--/v--> percent of the power running back. (b) ⟨n⟩ of the clouds, whose atoms are at six phases of the standing wave. Every tone keeps its settings.*

The returned beam is shifted by f_A and makes no standing wave with the forward beam. In the stretched scheme both beams have the same circular polarization, so that they interfere in a pattern that moves past the atoms. The light shift of |2,+1⟩ then oscillates by up to <!--v:beat_shift-->0.25<!--/v--> MHz at <!--v:beat_f-->400<!--/v--> MHz. Neither the motion nor the dark state follows, whose phase turns by less than 10⁻³ rad.

A window that reflects the control back into the core keeps its frequency and the direction in which its field turns. With ρ the reflected share the amplitude of the control at a site lies between 1 − ρ^1/2 and 1 + ρ^1/2 of its value. For ρ = 0.01 the light shift differs by up to ±<!--v:wave-->20<!--/v--> percent from site to site, and the narrow resonance leaves the red sideband.

An atom at rest shows this effect at the worst phase (Fig. 27.4a). In the moving clouds one percent raises ⟨n⟩ of the design of chapter 13 to <!--v:standing_1_d2_tone-->0.063<!--/v--> and that of the clock pair of the D1 line from <!--v:standing_0_d1-->0.018<!--/v--> to <!--v:standing_1_d1-->0.023<!--/v-->. ⟨n⟩ of the stretched pairs rises from <!--v:standing_0_d2_stretched-->0.011<!--/v--> to <!--v:standing_1_d2_stretched-->0.014<!--/v--> on the D2 line and from <!--v:standing_0_d1_stretched-->0.012<!--/v--> to <!--v:standing_1_d1_stretched-->0.017<!--/v--> on the D1 line (Fig. 27.4b). No setting of the light corrects this, since the intensity differs from site to site.

The optics behind the fiber therefore have to suppress this light. A coated window reflects a few tenths of a percent, and a tilt of one degree sends this light out of the core. The light that the acousto-optic modulator does not diffract has the frequency of the control as well. In the stretched scheme it also has its polarization, so that the blocks behind the modulator must stop it.

The [appendix](APPENDIX.md) gives the effective Hamiltonian and the light of a standing wave. The [validation](VALIDATION.md) holds the numerical checks.
