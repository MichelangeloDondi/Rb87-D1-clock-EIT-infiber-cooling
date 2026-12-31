# 19. Light in two guided modes

<!-- begin nav -->
[← 18. Initial temperature and a second drive tone](../18_initial_temperature/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [20. Loading and transport →](../20_transport/README.md)
<!-- end nav -->

The earlier chapters take every beam in the fundamental mode LP₀₁ of the hollow core. The core guides more modes, and a beam that enters the fiber excites several of them. This chapter puts a share of the power into LP₀₂, the next mode with the symmetry of the model. It analyzes the photographs of the guided light with these two modes and follows four clouds in them.

The flat top of the photographs needs at least <!--v:share_65-->1.35<!--/v--> percent of the power in LP₀₂. The two modes beat along the fiber, so that the same light is peaked a millimeter further and the depth of the lattice changes twofold. With one percent in every beam ⟨n⟩ of the design of [chapter 13](../13_second_drive/README.md) rises from <!--v:pure_d2_tone-->0.027<!--/v--> to <!--v:both10_d2_tone-->0.040<!--/v-->. A beam of <!--v:waist_none-->18.4<!--/v--> µm at the entry of the fiber excites no LP₀₂ and still couples <!--v:power_none-->97<!--/v--> percent of its power into LP₀₁.

The two cooling beams enter at opposite ends, so that their profiles differ along the fiber. The clock pair then reaches between <!--v:launch10_clock_low-->0.023<!--/v--> and <!--v:launch10_clock_high-->0.088<!--/v--> with one percent of LP₀₂ in every beam, by the launch. The stretched pair stays at or below <!--v:launch10_stretched_high-->0.012<!--/v--> ([the last section](#the-launch-of-the-two-cooling-beams)).

## Two modes in the core

![The depth of the lattice along the fiber with two guided modes, the profile of the photographed light against that of one and of two modes, and their difference against the share of the second mode](images/fig1_modes.png)

*__Fig. 19.1. The lattice in the light of two modes.__ (a) The depth of the lattice along the fiber, with contours at 100, 300, 500 and 700 µK, when each beam has <!--v:share_65-->1.35<!--/v--> percent of its power in LP₀₂. The arrow marks the phase of the photograph. (b) The intensity across the core in the photograph at 6.5 W, in LP₀₁ and in the two modes. (c) The rms difference between each photograph and the light of two modes, at the phase that fits best.*

A share s of the power in LP₀₂ gives the field

```math
e(r,\varphi) = \sqrt{1-s} J_0(u_{01}r/a_\mathrm{c}) + \sqrt{s} \frac{J_1(u_{01})}{|J_1(u_{02})|} e^{i\varphi} J_0(u_{02}r/a_\mathrm{c}), \qquad (19.1)
```

relative to that of LP₀₁ on the axis at the same power. The radius a_c belongs to the [guided mode](../../docs/APPARATUS.md#the-guided-mode), and u₀₁ and u₀₂ are the first two zeros of J₀. The two modes propagate at different speeds, so that the phase φ grows along the fiber. It returns after the beat length

```math
L_\mathrm{b} = \frac{4\pi k a_\mathrm{c}^2}{u_{02}^2 - u_{01}^2}, \qquad (19.2)
```

which is <!--v:beat_1064-->2.0<!--/v--> mm for the lattice and <!--v:beat_780-->2.8<!--/v--> mm for light at 780 nm. A cloud of a few millimeters therefore meets every phase. The two colors beat with different lengths, so that their phases do not depend on each other along the fiber. The clouds are means over pairs of independent phases.

The two amplitudes add on the axis, so that a small share changes the intensity much. One percent in LP₀₂ takes it from <!--v:lo_1-->0.71<!--/v--> to <!--v:hi_1-->1.32<!--/v--> times that of LP₀₁ within a millimeter.

The [photograph](../../docs/APPARATUS.md#transverse-intensity-profile) of the light guided at 96 to 97 percent transmission has a flat top. Eq. (19.1) reproduces it with φ = π and s = <!--v:share_65-->1.35<!--/v--> percent, within <!--v:rms_65-->4<!--/v--> percent rms over the core. LP₀₁ alone misses it by <!--v:rms0_65-->20<!--/v--> percent. The photograph with the laser at 10 W needs <!--v:share_10-->0.76<!--/v--> percent. The radius of the laser beam changes with its power, and with it the share that it launches (Fig. 19.4b).

These shares are lower limits. The phase at the end of the fiber is not known, and more light in LP₀₂ at another phase fits almost as well (Fig. 19.1c). At φ = <!--v:phase_other-->130<!--/v-->° the photograph needs <!--v:share_other-->3.2<!--/v--> percent, within <!--v:rms_other-->5<!--/v--> percent rms. The reading also assumes a linear camera and the modes of a round core.

The flat top thus belongs to one place along the fiber. With the smallest share in both lattice beams the depth on the axis varies between <!--v:depth_lo-->358<!--/v--> and <!--v:depth_hi-->735<!--/v--> µK (Fig. 19.1a).

## The clouds

![The mean axial occupation of four clouds against the share of the power in the second mode, in the lattice beams, in the cooling light and in both](images/fig2_shares.png)

*__Fig. 19.2. Four clouds in the light of two modes.__ ⟨n⟩ between 7 and 10 ms against the share of the power in LP₀₂, (a) in the lattice beams, (b) in the cooling light and (c) in both. Every setting is that of one mode. The atoms are at every phase of the two modes.*

One percent in every beam raises ⟨n⟩ of the design of chapter 13 by <!--v:rise_both10_d2_tone-->48<!--/v--> percent (Fig. 19.2c). The D1 line without a pump rises by <!--v:rise_both10_d1-->32<!--/v--> percent and the stretched pairs by <!--v:rise_both10_d2_stretched-->72<!--/v--> percent on the D2 line and <!--v:rise_both10_d1_stretched-->67<!--/v--> percent on the D1 line. A share of 0.3 percent raises the design by <!--v:rise_both3_d2_tone-->11<!--/v--> percent and changes the other clouds by about their statistical errors. Three percent raise the four clouds <!--v:factor_lo-->2.6<!--/v--> to <!--v:factor_hi-->3.5<!--/v--> times.

For the design of chapter 13 the cooling light has a larger effect than the lattice. The light shift that places the narrow resonance follows the intensity, while the axial frequency follows the square root of the depth. The same share therefore moves the resonance twice as far from the red sideband when it is in the cooling light.

For the stretched pair on the D2 line the deepest sites are the hottest. With one percent in the lattice beams alone it has ⟨n⟩ = <!--v:deep_d2_stretched-->0.029<!--/v--> in the fifth of the sites with the deepest lattice, and <!--v:rest_d2_stretched-->0.012<!--/v--> in the others. There the red sideband and the line move with the depth, while the light keeps its settings. In a lattice twice as deep, with the light adjusted to it, the same pair reaches <!--v:strong_d2_stretched-->0.014<!--/v--> ([chapter 17](../17_stretched_pair/APPENDIX.md)).

## Light optimized for two modes

![The mean axial occupation of the configurations of both lines in one mode and in two modes, at the settings of one mode and at settings optimized for two](images/fig3_clouds.png)

*__Fig. 19.3. Every configuration with one percent of the light in LP₀₂.__ ⟨n⟩ between 7 and 10 ms (a) on the D2 line and (b) on the D1 line. The settings for one mode are those of [chapter 14](../14_polarization/README.md#optimized-light-at-each-purity), and with the shifting tone those of chapters [33](../33_aom_light/README.md) and [34](../34_cooling_channels/README.md#light-shift-by-a-further-tone). Both cooling beams have the same profile, except at the least favorable [launch](#the-launch-of-the-two-cooling-beams), for which the settings are optimized again.*

With one percent in LP₀₂ and every setting searched for this light the clock pair with one EOM reaches <!--v:two_d2_clock_eom_searched-->0.025<!--/v-->, compared with <!--v:two_d2_clock_eom_one-->0.016<!--/v--> in one mode (Fig. 19.3a). In the settings for one mode it has <!--v:two_d2_clock_eom_held-->0.024<!--/v-->, the same within the errors. The stretched pair with an AOM for each tone reaches <!--v:two_d2_stretched_aoms_searched-->0.0068<!--/v-->, compared with <!--v:two_d2_stretched_aoms_one-->0.0058<!--/v-->.

On the D1 line this share raises ⟨n⟩ by a factor of <!--v:held_d1_low-->1.7<!--/v--> to <!--v:held_d1_high-->3.2<!--/v--> in the light for one mode, compared with <!--v:held_d2_low-->1.3<!--/v--> to <!--v:held_d2_high-->1.7<!--/v--> on the D2 line (Fig. 19.3b). The clock pair with a pump laser and the stretched pair with one EOM rise most. The search brings their clouds to <!--v:two_d1_clock_laser_searched-->0.032<!--/v--> and <!--v:two_d1_stretched_eom_searched-->0.013<!--/v-->. It takes a smaller detuning Δ ([Table 19.1](APPENDIX.md#a-the-settings-optimized-in-two-modes)), which widens the narrow resonance of the first pair on the axis from <!--v:width_laser_one-->16<!--/v--> to <!--v:width_laser_two-->33<!--/v--> kHz. A wider resonance tolerates larger differences of the light shift between the sites. The search changes the other clouds by less than three standard errors.

These values hold for equal profiles of the two cooling beams, the most favorable launch for the clock pair of the D2 line. Each configuration of the D2 line then has a lower ⟨n⟩ than the same one of the D1 line without the [shifting tone](../34_cooling_channels/README.md#light-shift-by-a-further-tone). At the least favorable launch the clock pairs change their order. That of the D2 line with one EOM reaches <!--v:two_d2_clock_eom_worst-->0.060<!--/v-->, and that of the D1 line with a pump laser <!--v:two_d1_clock_laser_worst-->0.034<!--/v-->. The returned repumper causes this. It shifts |2,+1⟩ on the axis by <!--v:returned_d2-->−147<!--/v--> kHz on the D2 line, mostly through |3′,+2⟩, and by <!--v:returned_d1-->−4<!--/v--> kHz on the D1 line.

The stretched pairs keep their order. The shifting tone runs with the control and has its profile. With it the two pairs of the D1 line reach <!--v:two_d1_clock_toned_searched-->0.0082<!--/v--> and <!--v:two_d1_stretched_toned_searched-->0.0064<!--/v--> at the most favorable launch. At the least favorable one they have <!--v:two_d1_clock_toned_worst-->0.0067<!--/v--> and <!--v:two_d1_stretched_toned_worst-->0.0061<!--/v-->, the same values within the errors.

A smaller share of LP₀₂ lowers ⟨n⟩ more than any new settings.

## Tests of the second mode

![The distribution of the axial frequency over the atoms for four shares of the second mode, and the share that a launched beam gives against its radius](images/fig4_test.png)

*__Fig. 19.4. Signatures and launch of the second mode.__ (a) The axial frequencies of the atoms at the start for four shares in the lattice beams. (b) The share that a centered Gaussian beam gives against its 1/e² radius at the entry of the fiber. The gray line marks the best coupling into LP₀₁.*

The axial frequency follows the local depth. In one mode no atom oscillates above <!--v:wz-->301<!--/v--> kHz, and the blue sideband of the [Raman pulse](../15_raman_thermometry/README.md) ends there. One percent in LP₀₂ moves this edge to <!--v:wz_hi_1-->346<!--/v--> kHz (Fig. 19.4a). The outer edge of the blue sideband therefore measures the share in the lattice.

The launch determines the share. A centered beam of <!--v:waist_best-->16.8<!--/v--> µm couples best into LP₀₁, with <!--v:power_best-->98<!--/v--> percent of its power, and leaves <!--v:share_best-->0.6<!--/v--> percent of the guided power in LP₀₂ (Fig. 19.4b). A beam of <!--v:waist_none-->18.4<!--/v--> µm excites no LP₀₂ and still couples <!--v:power_none-->97<!--/v--> percent into LP₀₁. The photograph corresponds to a beam at least <!--v:waist_photo-->5<!--/v--> percent smaller than the best one.

A beam off the axis also excites modes without this symmetry, which the model omits ([validation](VALIDATION.md#b-the-light)). The settings are in the [appendix](APPENDIX.md).

## The launch of the two cooling beams

![The mean axial occupation of the clock pair and of the stretched pair against the sum of the phases of the two cooling beams for three shares of the second mode, and against the length of the fiber for Gaussian beams](images/fig5_launch.png)

*__Fig. 19.5. The launch of the two cooling beams.__ ⟨n⟩ of the two pairs of the D2 line in the light of one laser with the EOM, in the settings for one mode. (a) With three shares of every beam in LP₀₂, against the sum of the phases of the two beams. A sum and its opposite give the same pairs of profiles, so that the curves are even. (b) For centered Gaussian beams of <!--v:beam_radius-->18.4<!--/v--> µm against the length of the fiber.*

The sections above give both cooling beams the same profile at every place. They enter the fiber at opposite ends and run against each other. At the height z the phases between their two modes are

```math
\varphi_\mathrm{f} = a + 2\pi z/L_\mathrm{b}, \qquad \varphi_\mathrm{r} = b - 2\pi z/L_\mathrm{b}, \qquad (19.3)
```

with a and b set where the beams enter. Every atom meets another pair of phases, but their sum a + b is the same for all of them. The launch determines it. The two profiles are equal for the sum zero. For the sum π one beam is peaked where the other one is flat.

This has an effect on the clock pair. The light shifts of the control and of the returned repumper must have the same profile away from the axis, or the resonance leaves the red sideband. With one percent in every beam ⟨n⟩ is <!--v:launch10_clock_low-->0.023<!--/v--> at best and <!--v:launch10_clock_high-->0.088<!--/v--> at worst (Fig. 19.5a), and <!--v:launch10_clock_mean-->0.053<!--/v--> on average over the launches. With 0.2 percent the worst launch gives <!--v:launch2_clock_high-->0.027<!--/v-->, and with 3 percent <!--v:launch30_clock_high-->0.22<!--/v-->. The stretched pair depends little on the launch, with <!--v:launch10_stretched_low-->0.0091<!--/v--> to <!--v:launch10_stretched_high-->0.012<!--/v--> at one percent.

A centered Gaussian beam of <!--v:beam_radius-->18.4<!--/v--> µm excites no LP₀₂, and any radius between <!--v:waist_from-->17.4<!--/v--> and <!--v:waist_to-->19.6<!--/v--> µm gives it less than 0.2 percent of the guided power. It still puts <!--v:beam_other-->0.8<!--/v--> percent of the guided power into the modes up to LP₀₈, <!--v:beam_third-->0.30<!--/v--> percent of it into LP₀₃ and <!--v:beam_fourth-->0.19<!--/v--> percent into LP₀₄. Their beat lengths are 1.0 and 0.5 mm, so that the sums of their phases change with the length of the fiber. The clock pair, which has <!--v:alone_clock-->0.016<!--/v--> in LP₀₁ alone, reaches between <!--v:beams_clock_low-->0.024<!--/v--> and <!--v:beams_clock_high-->0.062<!--/v--> over the five lengths (Fig. 19.5b). The stretched pair reaches between <!--v:beams_stretched_low-->0.0081<!--/v--> and <!--v:beams_stretched_high-->0.017<!--/v-->, compared with <!--v:alone_stretched-->0.0068<!--/v--> in LP₀₁ alone.

The five lengths lie near 100 mm, and [the fiber in the vacuum chamber](../../docs/APPARATUS.md#the-guided-mode) is longer. The length enters through the phases alone. For ten lengths near 1 m and 1.5 m the estimate lies between <!--v:lengths_low-->0.027<!--/v--> and <!--v:lengths_high-->0.052<!--/v-->, against <!--v:near_low-->0.025<!--/v--> to <!--v:near_high-->0.062<!--/v--> for the five. The loss along the fiber is left out.

Most of this comes from the F = 2 repumper, the strongest returned tone. In the estimate for one percent at the worst launch ⟨n⟩ is <!--v:tone_all-->0.091<!--/v-->. It is <!--v:tone_repumper-->0.082<!--/v--> when the repumper alone has the returned profile, and <!--v:tone_probe-->0.022<!--/v--> when the probe alone has it.

Optics that image the end of the fiber on the mirror return every mode with its own phase, and the same span of values applies. [Chapter 47](../47_launch/README.md) lowers the share of the higher modes with an iris in front of the launch lens and follows beams beside the axis.
