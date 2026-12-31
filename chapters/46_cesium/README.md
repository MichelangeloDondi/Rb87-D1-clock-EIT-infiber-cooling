# 46. Cesium in the same lattice

<!-- begin nav -->
[← 45. Raman pulses with the light of the lattice](../45_lattice_light/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [47. Launch of the light into the fiber →](../47_launch/README.md)
<!-- end nav -->

Cesium is the other alkali atom of the experiments with cold atoms in hollow-core fibers [1]. This chapter puts ¹³³Cs into the lattice of the study and cools it with free tones on its two lines at 895 and 852 nm. The pairs of sublevels are those of the chapters on rubidium, with the light optimized in the same way.

Cesium reaches a lower ⟨n⟩ than ⁸⁷Rb in pure light on both lines (Fig. 46.3). On the D1 line, with the further tone of [chapter 34](../34_cooling_channels/README.md#light-shift-by-a-further-tone), the stretched pair reaches ⟨n⟩ = <!--v:cs_d1_stretched_pure-->0.0029<!--/v--> against <!--v:rb_d1_stretched_pure-->0.0044<!--/v-->. On the D2 line four tones bring it to <!--v:cs_d2_stretched_pure-->0.0042<!--/v--> against <!--v:rb_d2_stretched_pure-->0.0058<!--/v-->. The lattice traps cesium deeper at the same power and shifts its lines less. Cesium has no clock pair that a pump fills, so that each of its schemes takes a field that repeats within about 10 mG.

## Atomic properties of cesium

![The excited hyperfine levels of rubidium and of cesium, the properties of cesium in the lattice over those of rubidium, and the two-photon resonances of their Λ systems against the field](images/fig1_levels.png)

*__Fig. 46.1. Cesium beside ⁸⁷Rb.__ (a) The excited hyperfine levels of both lines above the lowest one. (b) The properties of cesium over those of ⁸⁷Rb at the same power of the lattice. The recoil is that of a photon of the D2 line. (c) The two-photon resonance of each Λ system of the σ⁺ probe and the σ⁻ control against that of the clock pair, in gray for ⁸⁷Rb. The circles mark the clock fields, and the band has the width of the two red and blue sidebands.*

The nuclear spin of ¹³³Cs is 7/2. Its ground levels F = 3 and F = 4 lie 9.19 GHz apart and hold sixteen sublevels, compared with eight in ⁸⁷Rb. An EOM for each beam with a drive near this interval makes the tones, as for ⁸⁷Rb in [chapter 33](../33_aom_light/README.md#electro-optic-modulator-in-each-beam). AOMs alone would have to bridge three times the interval of ⁸⁵Rb. The excited levels of the D1 line lie <!--v:d1_MHz-->1168<!--/v--> MHz apart, against 817 MHz in ⁸⁷Rb (Fig. 46.1a).

The lines of cesium lie closer to the light of the lattice. The same power makes the sites <!--v:deeper-->1.7<!--/v--> times deeper, <!--v:depth-->0.91<!--/v--> mK, compared with 0.54 mK. The atom is also heavier, so that its axial frequency stays near that of rubidium, at <!--v:axial-->317<!--/v--> kHz. A photon then gives half as many axial quanta (Fig. 46.1b).

The light shift of the lines has the largest effect. It follows from Eq. (22.1) of [chapter 22](../22_trapping_wavelength/README.md#the-polarizabilities). At 1064 nm the excited levels of rubidium rise by nearly twice the depth. Those of cesium shift little on the D2 line, whose shift is <!--v:shift_d2-->1.0<!--/v--> times the depth against 2.6 times for rubidium. The spread of the detuning across the core falls by the same factor. On the D1 line the factor is <!--v:shift_d1-->1.4<!--/v--> against 2.8.

## The pairs

The probe and the control of the clock scheme join |3,m⟩ and |4,m + 2⟩. In a field along the fiber cesium has <!--v:systems-->four<!--/v--> such Λ systems, which lie 0.70 MHz/G apart (Fig. 46.1c). The clock pair |3,−1⟩, |4,+1⟩ keeps its frequency at <!--v:clock_field-->1.39<!--/v--> G. σ⁻ light on F = 3 leaves |3,−3⟩ dark. A pump therefore prepares the end pair |3,−3⟩, |4,−1⟩, as for [⁸⁵Rb](../31_rubidium85/README.md). Its frequency moves by <!--v:slope_end-->1.4<!--/v--> MHz/G. In ⁸⁷Rb the end pair is the clock pair itself. The stretched pair |3,+3⟩, |4,+3⟩ moves by <!--v:slope_stretched-->2.1<!--/v--> MHz/G, against 1.40 MHz/G in ⁸⁷Rb.

## The resonance across the core

![The narrow resonance of the end pair above the red sideband against the distance from the axis for both atoms and lines, and the rate of the cooling](images/fig2_across.png)

*__Fig. 46.2. The cooling across the core with four tones.__ The distance of the narrow resonance of the end pair from the red sideband (a) on the D1 line and (b) on the D2 line. The bands have the full width of the resonance at half maximum. (c) The rate from n = 1 to n = 0 of an atom in the dark state. The end pair of ⁸⁷Rb is its clock pair.*

An atom cools where the narrow resonance meets its red sideband. On the D1 line of ⁸⁷Rb the resonance starts <!--v:rb_axis-->85<!--/v--> kHz above the sideband on the axis and ends <!--v:rb_edge-->91<!--/v--> kHz below it at 16 µm. In cesium it stays within <!--v:cs_most-->16<!--/v--> kHz up to 15 µm (Fig. 46.2a). The cooling then acts on every orbit.

Two terms of Eq. (34.1) of [chapter 34](../34_cooling_channels/README.md#the-rate-across-the-core) cause this difference. The lattice shifts the line of cesium less, by <!--v:cs_ratio-->0.35<!--/v--> of the detuning of the control, compared with <!--v:rb_ratio-->0.52<!--/v-->. The light shift of the control then falls more slowly toward the edge.

The other term is the shift of the pair by the remaining tones. It is <!--v:cs_S-->101<!--/v--> kHz for cesium and −<!--v:rb_S-->34<!--/v--> kHz for ⁸⁷Rb. The repumper of cesium lies 200 MHz below its transition and lowers |4,−1⟩ through F′ = 3. In ⁸⁷Rb the σ⁺ repumper cannot do this, since F′ = 1 has no sublevel with m′ = 2 for |2,+1⟩. A further tone takes this part there.

On the D2 line both atoms already follow the sideband with four tones (Fig. 46.2b). The upper hyperfine levels F′ = 5 of cesium and F′ = 3 of ⁸⁷Rb supply most of the shift.

## The moving clouds

![⟨n⟩ of the best pairs of cesium and of rubidium on both lines, for three initial temperatures, impure light, a field that scatters and several atoms in a site](images/fig3_clouds.png)

*__Fig. 46.3. The clouds of cesium and of rubidium.__ ⟨n⟩ between 7 and 10 ms, with the light optimized for each condition. The D1 line has the further tone and the D2 line four tones. The end pair of ⁸⁷Rb is its clock pair. ⁸⁵Rb is from [chapter 33](../33_aom_light/README.md#both-isotopes-from-the-same-vapor). (a) The initial temperatures 100/15 µK (left bar), 200/30 µK (disk) and 400/60 µK (right bar). (b) Light of 20 dB (disk) and 10 dB (square). (c) A field that scatters by 10 mG (disk) and 20 mG (square). (d) 1.4 partners (disk) and 14 partners (square) in a site.*

With one atom in a site and pure light ⟨n⟩ of the end pair of the D1 line falls from <!--v:rb_d1_clock_pure-->0.0049<!--/v--> for ⁸⁷Rb to <!--v:cs_d1_clock_pure-->0.0036<!--/v-->, and that of the stretched pair from <!--v:rb_d1_stretched_pure-->0.0044<!--/v--> to <!--v:cs_d1_stretched_pure-->0.0029<!--/v-->. On the D2 line the two pairs go from <!--v:rb_d2_clock_pure-->0.011<!--/v--> and <!--v:rb_d2_stretched_pure-->0.0058<!--/v--> to <!--v:cs_d2_clock_pure-->0.010<!--/v--> and <!--v:cs_d2_stretched_pure-->0.0042<!--/v-->. From a cloud at 100/15 µK the stretched pair of the D1 line reaches <!--v:cs_d1_stretched_cold-->0.0017<!--/v--> (Fig. 46.3a).

In impure light this difference vanishes. At 10 dB the end pair reaches <!--v:cs_d1_clock_10dB-->0.019<!--/v--> on the D1 line and <!--v:cs_d2_clock_10dB-->0.039<!--/v--> on the D2 line, above the <!--v:rb_d1_clock_10dB-->0.012<!--/v--> and <!--v:rb_d2_clock_10dB-->0.023<!--/v--> of ⁸⁷Rb. The stretched pairs of the two atoms on the D1 line reach the same ⟨n⟩, <!--v:cs_d1_stretched_10dB-->0.0099<!--/v--> and <!--v:rb_d1_stretched_10dB-->0.010<!--/v--> (Fig. 46.3b).

The field has to repeat better. The stretched pair moves by 2.1 kHz/mG, 1.5 times as much as that of ⁸⁷Rb. A scatter of 20 mG from run to run raises ⟨n⟩ on the D1 line to <!--v:cs_d1_stretched_20mG-->0.023<!--/v-->, compared with <!--v:rb_d1_stretched_20mG-->0.012<!--/v--> (Fig. 46.3c). The end pair of cesium moves by 1.4 kHz/mG, while the clock pair of ⁸⁷Rb keeps its frequency.

Two atoms in one site collide <!--v:met-->6.6<!--/v--> times per second, compared with <!--v:met_87-->7.1<!--/v--> for ⁸⁷Rb. A collision gives an atom <!--v:quanta-->1.0<!--/v--> axial quanta, compared with <!--v:quanta_87-->2.0<!--/v-->. The s wave of cesium has a zero near 230 µK, so that the cross section at 200 µK is <!--v:sigma_ratio-->44<!--/v--> times smaller than at 20 µK, and most collisions are slow. With 14 partners the pairs of the D2 line reach <!--v:cs_d2_clock_14p-->0.036<!--/v--> and <!--v:cs_d2_stretched_14p-->0.023<!--/v-->, compared with <!--v:rb_d2_clock_14p-->0.054<!--/v--> and <!--v:rb_d2_stretched_14p-->0.032<!--/v--> (Fig. 46.3d). On the D1 line the stretched pairs of cesium and ⁸⁷Rb reach the same value, <!--v:cs_d1_stretched_14p-->0.034<!--/v--> and <!--v:rb_d1_stretched_14p-->0.034<!--/v-->. ⁸⁵Rb reaches <!--v:rb85_d1_stretched_14p-->0.014<!--/v-->, since its atoms heat each other least ([chapter 33](../33_aom_light/README.md#both-isotopes-from-the-same-vapor)).

The [appendix](APPENDIX.md) gives the atomic data and the settings, and the [validation](VALIDATION.md) the tests of the model with this atom.

## References

1. T. Yoon and M. Bajcsy, Phys. Rev. A **99**, 023415 (2019).
