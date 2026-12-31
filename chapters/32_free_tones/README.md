# 32. Light with free tones

<!-- begin nav -->
[← 31. ⁸⁵Rb in the same lattice](../31_rubidium85/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [33. Light from acousto-optic modulators alone →](../33_aom_light/README.md)
<!-- end nav -->

The designs of this study take their light from one laser with an electro-optic modulator (EOM) and a returned beam. The tones of this light share their distances and their power ratios, and the returned beam holds at most half of the power. This chapter gives every tone its own frequency, power and end of the fiber. Modulators that deflect each tone into a beam of its own can make such light.

Free tones cool the clock pair of the D2 line to ⟨n⟩ = <!--v:n_d2_clock-->0.011<!--/v-->, against <!--v:old_d2_clock-->0.016<!--/v--> in the light of the EOM. The stretched pair of this line reaches <!--v:n_d2_stretched-->0.0058<!--/v-->, against <!--v:old_d2_stretched-->0.0068<!--/v-->. Both kinds of light have every setting optimized ([chapter 14](../14_polarization/README.md#optimized-light-at-each-purity)). Every value is that of a moving cloud from 200/30 µK between 7 and 10 ms.

## Four tones

![The four free tones of the clock pair and of the stretched pair on the D2 line, with every sublevel at its computed energy](images/fig1_scheme.png)

*__Fig. 32.1. The free tones on the D2 line,__ (a) for the clock pair and (b) for the stretched pair, at the settings of the clouds. The shaded arrows form the Λ system, and the circle marks its two-photon resonance. A star marks a tone within a linewidth of a transition. F′ = 3 is left out.*

Each pair needs four tones. The control and the probe enter opposite ends of the fiber, as in the other chapters. The pump acts on F = 1 and leaves the sublevel of the probe dark, and the repumper empties F = 2. For the clock pair the pump is σ⁻ light near F′ = 1 and the repumper σ⁺ light (Fig. 32.1a).

The stretched pair |1,+1⟩, |2,+1⟩ has a σ⁺ control and a σ⁺ probe. Its atoms collect in |2,+2⟩, which this light leaves alone. With the EOM a field at an angle to the fiber empties this sublevel ([chapter 17](../17_stretched_pair/README.md)). A free repumper with σ⁻ light does so in a field along the fiber (Fig. 32.1b). The pump is σ⁺ light, which leaves |1,+1⟩ dark on F′ = 1.

A cloud now has nine settings. Four belong to the pair: its detuning, its light shift, its power ratio and its two-photon detuning. The fifth is the field, and the pump and the repumper add a detuning and a power each. A search with trajectories would take days. An estimate that follows the populations of the axial levels takes a second for each setting ([Appendix A](APPENDIX.md#a-the-estimate)). It finds the settings, and trajectories give the values. Where the common search of [chapter 14](../14_polarization/README.md#optimized-light-at-each-purity) gives a lower ⟨n⟩ with the same tones, its cloud is shown.

## The moving clouds

![The mean axial occupation of the moving clouds with free tones and with the light of one laser](images/fig2_clouds.png)

*__Fig. 32.2. Free tones against the light of one laser.__ ⟨n⟩ of the moving cloud from 200/30 µK in pure light, with its value at an extinction ratio of 20 dB. Every setting is optimized for each ratio. The open symbols are the light of one laser ([chapter 14](../14_polarization/README.md#optimized-light-at-each-purity)).*

On the D2 line free tones lower ⟨n⟩ of the clock pair by a factor of <!--v:gain_d2_clock-->1.4<!--/v--> and that of the stretched pair by <!--v:gain_d2_stretched-->1.2<!--/v--> (Fig. 32.2). On the D1 line the two pairs reach <!--v:n_d1_clock-->0.015<!--/v--> and <!--v:n_d1_stretched-->0.0086<!--/v-->. For the stretched pair the light of the EOM gives the lower ⟨n⟩, <!--v:old_d1_stretched-->0.0064<!--/v--> in a tilted field. The clock pair of this line no longer needs a field near zero. After 10 ms <!--v:home_d2_clock-->99<!--/v--> percent of the atoms of the D2 clock pair are in |1,−1⟩, and each atom has scattered <!--v:photons_d2_clock-->28<!--/v--> photons.

Such light also suits ⁸⁵Rb, whose tones AOMs can make without an EOM. [Chapter 33](../33_aom_light/README.md#both-isotopes-from-the-same-vapor) searches both isotopes alike in it.

## Contribution of each free tone

![The mean occupation from the light of the modulators to free tones, and the rate of cooling against the distance from the axis](images/fig3_freedoms.png)

*__Fig. 32.3. From one laser to free tones,__ for the clock pair of the D2 line. (a) ⟨n⟩ with the lines of the modulators, with four tones alone, and after each step that frees one more tone and searches all the free settings again. (b) The rate at which an atom in the dark state falls from n = 1 to n = 0, against its distance from the axis. The gray area is the radial distribution of the atoms.*

The EOM makes more lines than the scheme needs. Its first sideband also runs along +z with the control, where it is called the F = 1 repumper. Its σ⁻ light excites |1,−1⟩ to |2′,−2⟩ far from resonance and takes atoms out of the dark state. With every setting of this light optimized the line raises ⟨n⟩ from <!--v:lines_no_repumper-->0.013<!--/v--> to <!--v:lines-->0.016<!--/v--> (Fig. 32.3a). The other lines have no effect that the clouds resolve, and the four tones of Fig. 32.1 alone give <!--v:lines_four-->0.012<!--/v-->. An AOM for each tone makes no such line.

The light of the EOM also ties the tones to each other. The repumper is the returned carrier, so that its power is R times that of the control and its frequency differs by the shift of the AOM. Without the idle line these relations have little effect. ⟨n⟩ is <!--v:step_1-->0.013<!--/v--> with a free pump and a free repumper, and <!--v:step_2-->0.011<!--/v--> with a free pair as well. The two kinds of light cool at nearly the same rate at every distance from the axis (Fig. 32.3b).

The separate beams also need no way back through the fiber. The returned light of the EOM design crosses the fiber once more and the AOM twice. At the transmission measured last it would hold 0.14 of the forward power ([chapter 16](../16_light_powers/README.md#the-two-powers-in-the-apparatus)). With a share of 0.15 and every setting optimized for it the clock pair reaches <!--v:returned_today-->0.025<!--/v-->, <!--v:returned_factor-->2.2<!--/v--> times the value of the free tones. A free tone that loses light in the fiber only needs more of it at the entrance. This gain does not depend on the kind of modulator. It comes from the beam that each tone has for itself.

## Impure light, the field and the start

![The mean occupation of the four pairs against the extinction ratio, the scatter of the field and the initial temperature](images/fig4_conditions.png)

*__Fig. 32.4. Other conditions.__ ⟨n⟩ of the four pairs of ⁸⁷Rb against (a) the extinction ratio of every beam, (b) the scatter of the field from run to run and (c) the initial temperature. Every point has settings of its own. In (a) each value is the mean of two phases of the impurity.*

At 20 dB the clock pair of the D2 line reaches <!--v:n_d2_clock_20-->0.014<!--/v--> and the stretched pair <!--v:n_d2_stretched_20-->0.011<!--/v--> (Fig. 32.4a). At 10 dB they reach <!--v:n_d2_clock_10-->0.023<!--/v--> and <!--v:n_d2_stretched_10-->0.010<!--/v-->. The stretched pair then takes a field of <!--v:field_stretched_10-->50<!--/v--> G, and its repumper lies <!--v:repumper_stretched_10-->141<!--/v--> MHz from the transition. A field that scatters from run to run by 10 mG raises ⟨n⟩ of the stretched pair to <!--v:n_d2_stretched_mG10-->0.0070<!--/v--> and one that scatters by 20 mG to <!--v:n_d2_stretched_mG20-->0.012<!--/v--> (Fig. 32.4b). This field has no effect on the clock pair. From 400/60 µK the two pairs reach <!--v:n_d2_clock_hotter-->0.014<!--/v--> and <!--v:n_d2_stretched_hotter-->0.0070<!--/v--> (Fig. 32.4c).

The light of one laser with its EOM lowers ⟨n⟩ of the stretched pair to <!--v:own_pair_10-->0.0085<!--/v--> at 10 dB as well, in a field of 50 G at 9° from the fiber ([chapter 14](../14_polarization/README.md#optimized-light-at-each-purity)). Its second drive gives a weak σ⁺ line that empties |1,0⟩ ([chapter 17](../17_stretched_pair/README.md)). With this line as a fifth free tone the stretched pair reaches <!--v:lined_20-->0.0075<!--/v--> at 20 dB and <!--v:lined_10-->0.0086<!--/v--> at 10 dB, as in the light of the EOM.

On the D2 line the stretched pair is therefore the better choice in a field that repeats within 10 mG, at every extinction ratio. With a scatter of 20 mG the two pairs have the same ⟨n⟩, and beyond it the clock pair has the lower one.

## The power of each tone

![The mean occupation against the power of each of the four tones and of all of them together](images/fig5_powers.png)

*__Fig. 32.5. Errors of the powers__ on the D2 line for (a) the clock pair of Fig. 32.1, (b) the clock pair through F′ = 1 and (c) the stretched pair. One power changes and the others are held, or all change together. The points are moving clouds. The lines are the estimate, scaled to the cloud at the settings (open circle). Along the dotted lines the probe is set to its best frequency again.*

The powers of free tones can drift apart. The stretched pair stays below <!--v:highest_stretched-->0.0083<!--/v--> when any of them changes by 20 percent (Fig. 32.5c). The clock pair tolerates smaller errors, since its control and its repumper shift the two-photon resonance. An error of 5 percent in one of them gives ⟨n⟩ up to <!--v:moved_5_high_clock-->0.015<!--/v-->, and one of 20 percent up to <!--v:moved_high_clock-->0.12<!--/v--> (Fig. 32.5a). A search for the lowest mean over errors of 5 percent gives the same settings.

The D2 line has a second clock pair, through F′ = 1 and in a field of only <!--v:field_other-->0.5<!--/v--> G. It reaches <!--v:n_other-->0.019<!--/v--> with exact powers and up to <!--v:moved_high_other-->0.025<!--/v--> with the same errors of 20 percent (Fig. 32.5b).

With the probe set again to the resonance the same changes raise the estimate by a factor of <!--v:again_clock-->1.7<!--/v--> at most. A laboratory that uses the first pair has to hold both powers within <!--v:within_clock-->4<!--/v--> percent, or to search for the resonance after a drift. With 20 percent less power the probe moves by <!--v:shift_clock_control-->−35<!--/v--> kHz for the control and by <!--v:shift_clock_repumper-->+24<!--/v--> kHz for the repumper. The two shifts cancel in part when the power of the laser drifts, which changes all the tones together. ⟨n⟩ then rises to <!--v:power_clock_every_tone_80-->0.027<!--/v--> with 20 percent less power and to <!--v:power_clock_every_tone_120-->0.015<!--/v--> with 20 percent more.

The beams no longer share one path either. Their relative phase enters the dark state, and a path that changes at the speed v shifts the two-photon detuning by

```math
\delta\nu = \frac{v}{\lambda}. \qquad (32.1)
```

An error of <!--v:detuned_clock-->6<!--/v--> kHz raises ⟨n⟩ of the clock pair by half. It takes a speed of <!--v:path_speed_clock-->4.7<!--/v--> mm/s, far above the slow drifts of optical fibers and mirrors. An error of the field of <!--v:field_error_clock-->0.36<!--/v--> G gives the same detuning.

## The number of atoms

The weak tones also limit the number of atoms. In 10 ms the pump of the clock pair brings <!--v:pump_photons_clock-->7.5 × 10⁶<!--/v--> photons into the fiber and that of the stretched pair <!--v:pump_photons_stretched-->1.1 × 10⁶<!--/v-->. A cloud of 10⁴ atoms scatters <!--v:cloud_photons_clock-->3 × 10⁵<!--/v--> and <!--v:cloud_photons_stretched-->1.3 × 10⁵<!--/v--> photons from all the tones together.

The pump therefore loses at most <!--v:pump_share_clock-->4<!--/v--> and <!--v:pump_share_stretched-->12<!--/v--> percent of its light along this cloud. With half of the pump the estimate of the clock pair rises by only <!--v:half_pump_clock-->15<!--/v--> percent, and that of the stretched pair by less than <!--v:half_pump_under-->1<!--/v--> percent. Ten times more atoms need a stronger pump. Three times its power raises the estimate of the clock pair by <!--v:strong_pump_clock-->8<!--/v--> percent, and ten times its power that of the stretched pair by <!--v:strong_pump_stretched-->18<!--/v--> percent.

The [appendix](APPENDIX.md) derives the estimate and lists the settings, and the [validation](VALIDATION.md) compares the estimate with the master equation and with the clouds.
