# Chapter 14 validation

<!-- begin nav -->
[← 13. Optical pumping by a second tone on the EOM](../13_second_drive/README.md) · [14. Polarization purity](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [15. Raman thermometry →](../15_raman_thermometry/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. Two coherent components against an estimate](#a-two-coherent-components-against-an-estimate) · [B. The angles of the ellipses](#b-the-angles-of-the-ellipses) · [C. The trajectories](#c-the-trajectories) · [D. The motion across the core as a wave function](#d-the-motion-across-the-core-as-a-wave-function) · [E. Searches from other settings](#e-searches-from-other-settings) · [F. The axial levels](#f-the-axial-levels) · [Reproduction](#reproduction)
<!-- end contents -->

## A. Two coherent components against an estimate

![One atom on the axis with both components coherent and with the opposite one as a further incoherent tone](images/figV1_axis.png)

*__Fig. V14.1. One atom on the axis in the two models.__ ⟨n⟩ after 10 ms at the settings of the clouds, with 12 axial levels. These settings place the narrow resonance on the red sideband away from the axis, so that ⟨n⟩ on the axis is higher than in the earlier chapters.*

The [optics page](../../docs/OPTICS.md#polarization-purity-at-10-db) adds the opposite component of each tone as a further tone, without the coherence of the two and at the frequencies of pure light. At 30 dB this estimate agrees with the model of this chapter within <!--v:estimate_30-->10<!--/v--> percent. At 20 dB it agrees within <!--v:estimate_20-->12<!--/v--> percent where the field separates the sublevels.

At 10 dB the light shifts of the opposite components have an effect as well. On the D1 line at high field the estimate gives <!--v:guess_high_10-->0.64<!--/v-->, compared with <!--v:model_high_10-->0.30<!--/v-->, and <!--v:followed_high_10-->0.32<!--/v--> once its tones follow these shifts.

Near zero field the estimate misses the coherences that the opposite components create, such as the further Λ system of [Fig. 14.4](README.md#a-further-λ-system-near-zero-field). On the D1 line at 20 dB it gives <!--v:guess_d1_low_20-->0.052<!--/v--> in place of <!--v:model_d1_low_20-->0.075<!--/v-->. On the D2 line at 10 dB it gives <!--v:guess_d2_low_10-->0.072<!--/v-->, where the model gives <!--v:model_d2_low_10-->0.30<!--/v-->.

## B. The angles of the ellipses

![The occupation on the axis at 20 dB over the angles of the ellipses](images/figV2_angles.png)

*__Fig. V14.2. The angles of the two ellipses.__ ⟨n⟩ after 10 ms of one atom on the axis at 20 dB, with each ellipse at 0, 45, 90 and 135 degrees from the polarization of the lattice. On the D1 line only the angle of the returned ellipse moves, since a common rotation has no effect there.*

The angles have their largest effect on the D2 line without a pump. ⟨n⟩ at 20 dB ranges from <!--v:angle_lo_d2_low-->0.056<!--/v--> to <!--v:angle_hi_d2_low-->0.099<!--/v--> near zero field and from <!--v:angle_lo_d2_high-->0.16<!--/v--> to <!--v:angle_hi_d2_high-->0.40<!--/v--> at high field. With the second tone at the clock field it stays between <!--v:angle_lo_d2_tone-->0.070<!--/v--> and <!--v:angle_hi_d2_tone-->0.087<!--/v-->. The mean over the angles of the clouds lies within <!--v:mean_off-->2<!--/v--> percent of that over every angle.

## C. The trajectories

With pure light the clouds of this chapter repeat those of chapters 11 to 13 in another model, and [`checks.py`](checks.py) compares them. For atoms at rest the trajectories with elliptical light follow the master equation on both lines, near zero field and at the clock field ([`core/test_ensemble.py`](../../core/test_ensemble.py)). On the D1 line the clouds hold 40 radii and 16 axial levels, against 48 and 20 in chapter 12.

A second program, [`core/product_states.py`](../../core/product_states.py), shares only the measured constants with the study. For the clock pair with one EOM both follow an atom that is held 0, 6 or 12 µm from the axis. The light is that of 25 G, pure and at 10 dB, and that of 10 dB near 7 G. After 10 ms the two values of ⟨n⟩ differ by at most <!--v:held_gap-->12<!--/v--> percent.

The clouds start in |1,−1⟩. At 25 G clouds of 448 atoms that start in each of the eight ground sublevels reach between <!--v:start_lo-->0.012<!--/v--> and <!--v:start_hi-->0.014<!--/v--> in pure light, with errors of up to <!--v:start_error-->0.002<!--/v-->.

In a field turned from the fiber the estimate takes the model of [chapter 17](../17_stretched_pair/README.md) with every tone held. Along the fiber the two models give the same value within 0.04 percent.

## D. The motion across the core as a wave function

![The mean axial occupation against the time of two clouds with their whole motion as a wave function and of the same atoms on classical orbits, and the ratio of the two values](images/figV3_waves.png)

*__Fig. V14.3. Wave functions against classical orbits.__ (a) and (b) ⟨n⟩ of the same atoms from 200/30 µK in pure light. Their whole motion is a wave function in three dimensions (circles), or a classical orbit across the core with quantum states along the fiber (squares, eight orbits for each atom). (c) The ratio of the two values from 7 to 10 ms for every configuration in pure light and at extinction ratios of 20 and 10 dB, and the ratio over all the atoms (gray). R = 0.25 stands for a quarter of the light returned, and the last rows are the pair of ⁸⁵Rb ([chapter 33](../33_aom_light/README.md)).*

Every cloud of the study moves its atoms across the core on classical orbits. [`core/eit_3d.py`](../../core/eit_3d.py) replaces the orbits by the stationary states of the potential across the core. The light then acts on a wave function that covers a range of radii, and each photon changes the angular momentum about the axis. The equations are those of [Appendix E of chapter 36](../36_raman_cooling/APPENDIX.md#e-the-motion-in-three-dimensions), with the light of EIT cooling as the interaction. A step of 4 µs holds the motion between two photons, and halving the step finds the moment of each photon within 0.03 µs.

From 7 to 10 ms <!--v:wave_atoms-->300<!--/v--> atoms of the clock pair with one EOM on the D2 line reach ⟨n⟩ = <!--v:wave_d2_clock_eom-->0.0157 ± 0.0012<!--/v--> as wave functions and <!--v:orbit_d2_clock_eom-->0.0144 ± 0.0005<!--/v--> on their orbits. For the stretched pair the two values are <!--v:wave_d2_stretched_eom-->0.0067 ± 0.0010<!--/v--> and <!--v:orbit_d2_stretched_eom-->0.0074 ± 0.0008<!--/v-->.

The other configurations of the figure hold <!--v:wave_fewer-->150<!--/v--> atoms each. A few hot atoms carry much of ⟨n⟩, and in some configurations none of the 150 is hot. The error of a ratio therefore follows from the scatter of the orbits in all configurations together. It lies between <!--v:wave_least-->18<!--/v--> and <!--v:wave_most-->81<!--/v--> percent for one of them. Thirteen further sets of settings are stored beside those of the figure, among them the clock pair near 4 G with a quarter of the light returned. Over the <!--v:wave_all-->6,150<!--/v--> atoms of all <!--v:wave_cases-->39<!--/v--> sets the wave functions reach <!--v:wave_ratio-->0.99 ± 0.05<!--/v--> times the value of the orbits. The farthest set lies <!--v:wave_far-->2.9<!--/v--> of its own errors from this ratio. The clouds of the study therefore keep their classical orbits. The error of this ratio belongs to every ⟨n⟩ of the study beside the statistical one. [Chapter 39](../39_circular_lattice/VALIDATION.md#c-the-stretched-pair-in-two-other-programs) holds the same test in circular lattice light.

## E. Searches from other settings

![The estimates at the ends of further searches over the estimate at the settings of the chapter, for searches from other fields and pumps and from random settings](images/figV4_minima.png)

*__Fig. V14.4. Further searches.__ The estimate at the end of each search over that at the settings of Fig. 14.6. The searches start (a) from other fields and other light that empties the further sublevels, and (b) from random settings. Ratios above 9 stand at 9. Blue symbols are the clock pairs and red ones the stretched pairs.*

A descent ends in the nearest minimum. The resonances of the light that empties the further sublevels part these minima. Every configuration is therefore searched again in two ways (`python run.py minima`). The first one tries a grid of the field and of this light and goes on from the four best places that lie apart. The second one tries 1024 settings spread evenly over the whole range of every setting and goes on from the best six that lie apart.

The <!--v:minima_searches-->234<!--/v--> searches of the figure reach at most <!--v:minima_most-->9<!--/v--> percent below the settings of Fig. 14.6, apart from those of the clock pair of the D2 line with one EOM. For this pair the searches from other settings found the minimum in the field of 25 G ([Fig. 14.5](README.md#impure-light-in-a-stronger-field)). They also found the pump above |1,0⟩ → |1′,−1⟩ that Fig. 14.6 takes at 15 and 10 dB. The angle of <!--v:minima_angle-->17 to 19<!--/v--> degrees of the field for the stretched pair of the D1 line in impure light also comes from this test. Of the searches from random settings <!--v:minima_low-->11<!--/v--> percent end within 10 percent of the lowest known value. Three of them hold such an end in <!--v:minima_three-->30<!--/v--> percent of the cases, and all six in <!--v:minima_six-->52<!--/v--> percent.

The stored searches counted every step of the atoms outside the dark state as heating. They leave out light that cools these atoms, an [open question](../../docs/OPEN_QUESTIONS.md#2-the-returned-light-and-its-purity).

## F. The axial levels

A site on the axis binds 48 axial levels, and the clouds keep the lowest 16. Of the thermal atoms <!--v:hot_share-->0.8<!--/v--> percent start above them, half of these more than <!--v:hot_radius-->15<!--/v--> µm from the axis. The stage `hot` of `run.py` draws atoms by their starting level. It follows those of the levels 12 to 15 and 16 to 23 in groups of <!--v:hot_atoms-->2,200<!--/v--> and in sites that keep 24 levels. The first group also runs in sites that keep 16. The levels 8 to 11 change ⟨n⟩ by <!--v:hot_lower_clock-->0.0004 ± 0.0002<!--/v--> in the clock pairs and less in the stretched ones, and stay out of the sums.

![The mean axial occupation of twenty configurations for clouds whose sites keep sixteen axial levels, and with the atoms of the levels above them](images/figV5_hot.png)

*__Fig. V14.5. The atoms of the highest axial levels.__ ⟨n⟩ in pure light of clouds whose sites keep 16 axial levels (filled), and with the atoms of the levels 16 to 23 (open), also in light searched with them (diamonds). The colors stand for the D2 line (brown), the D1 line (black), ⁸⁵Rb (green) and the Raman pulses (vermilion). The shifting tone is that of [chapter 34](../34_cooling_channels/README.md#light-shift-by-a-further-tone).*

In the clock pair with one EOM <!--v:hot_trapped-->42<!--/v--> percent of the atoms from the levels 16 to 23 are still trapped after 10 ms, at ⟨n⟩ = <!--v:hot_n-->0.32<!--/v-->. The further levels add <!--v:hot_clock-->0.0017 ± 0.0004<!--/v--> to ⟨n⟩ of this pair in pure light, which then reaches <!--v:hot_clock_all-->0.0173 ± 0.0004<!--/v-->. They raise ⟨n⟩ of the pairs of the D2 line by <!--v:hot_near_low-->0.0008<!--/v--> to <!--v:hot_near_high-->0.0018<!--/v--> in pure light and at 10 dB. They raise that of the Raman pulses by <!--v:hot_pulses-->0.0002<!--/v--> at most.

Three lights cool these atoms little, since their settings were searched without them. The stretched pair of the D1 line with one EOM goes from <!--v:hot_d1s_from-->0.0064<!--/v--> to <!--v:hot_d1s_all-->0.015<!--/v-->, and the clock pair of this line with the pump laser from <!--v:hot_laser_from-->0.016<!--/v--> to <!--v:hot_laser_all-->0.034<!--/v-->. At 25 G the clock pair of the D2 line goes from <!--v:hot_field_from-->0.013<!--/v--> to <!--v:hot_field_all-->0.018<!--/v--> in pure light, from <!--v:hot_field_20_from-->0.015<!--/v--> to <!--v:hot_field_20_all-->0.019<!--/v--> at 20 dB and from <!--v:hot_field_10_from-->0.028<!--/v--> to <!--v:hot_field_10_all-->0.029<!--/v--> at 10 dB.

The stage `hot_light` searches the three again with an estimate that holds pairs of levels up to n = 20. The stretched pair of the D1 line then reaches <!--v:hot_light_d1s-->0.0102 ± 0.0008<!--/v--> in pure light, and <!--v:hot_d1s_20_light-->0.012<!--/v--> and <!--v:hot_d1s_10_light-->0.022<!--/v--> at 20 and 10 dB, compared with <!--v:hot_d1s_20_before-->0.026<!--/v--> and <!--v:hot_d1s_10_before-->0.026<!--/v-->. The clock pair with the pump laser reaches <!--v:hot_light_laser-->0.021 ± 0.001<!--/v-->, and <!--v:hot_laser_20_light-->0.023<!--/v--> and <!--v:hot_laser_10_light-->0.046<!--/v-->, compared with <!--v:hot_laser_20_before-->0.036<!--/v--> and <!--v:hot_laser_10_before-->0.056<!--/v-->. At 25 G the light found gives <!--v:hot_light_field-->0.0199 ± 0.0007<!--/v-->, no lower than the first light.

The stage `hot_elsewhere` follows ⁸⁵Rb and circular lattice light with every level. The stretched pair of ⁸⁵Rb goes from <!--v:hot_85d2_from-->0.017<!--/v--> to <!--v:hot_85d2_all-->0.022<!--/v--> on the D2 line and from <!--v:hot_85d1_from-->0.0083<!--/v--> to <!--v:hot_85d1_all-->0.0084<!--/v--> on the D1 line. In circular lattice light the stretched pair of the D1 line goes from <!--v:hot_circular_from-->0.0034<!--/v--> to <!--v:hot_circular_all-->0.0032<!--/v--> with one EOM and from <!--v:hot_circular_free_from-->0.0026<!--/v--> to <!--v:hot_circular_free_all-->0.0032<!--/v--> with independent tones, within the errors of these clouds.

These atoms belong to the thermal tail at 200/30 µK. From 100/15 µK <!--v:hot_cold-->0.01<!--/v--> percent start above level 15. The other pages give ⟨n⟩ without them.

## Reproduction

```bash
cd chapters/14_polarization
python run.py      # results/*.json, below 0.6 GB per process, needs the results of chapters 11 to 13
python plots.py    # images/ and the generated tables and numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

Each part of a stage is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository. A stage runs alone by its name, and for one cloud as `python run.py pump:D1_tone`.
