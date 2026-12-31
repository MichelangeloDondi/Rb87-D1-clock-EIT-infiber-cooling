# 45. Raman pulses with the light of the lattice

<!-- begin nav -->
[← 44. Tripods and double EIT](../44_tripods/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [46. Cesium in the same lattice →](../46_cesium/README.md)
<!-- end nav -->

The Raman pulses of [chapter 41](../41_sequences/README.md#pulses-from-a-second-laser) take a second laser near the D2 line. The lattice already sends strong light through the same core. This chapter uses it to drive the pulses. A modulator makes the line that they need, in a second beam at 1064 nm or in one of the two lattice beams themselves. The same sweeps measure the axial levels and cool the atoms. A microwave can replace the modulator when the polarizations of the lattice are turned.

With <!--v:whole-->30<!--/v--> mW in the core one sweep moves <!--v:one-->22<!--/v--> percent of the atoms in n = 1 to the other hyperfine level. Of those in n = 0 it moves fewer than <!--v:none-->0.01<!--/v--> percent. A measurement with 10⁵ atoms then gives the share of the excited atoms within <!--v:limit_light-->10<!--/v--> percent. For the microwave this uncertainty is <!--v:limit_mw-->9<!--/v--> percent, and for the train of [chapter 35](../35_repeated_pulses/README.md) near the D2 line <!--v:limit_train-->5<!--/v--> percent.

## Two pairs of photons

![The photons of the lattice and of the second beam at the site of an atom, the levels with their first sidebands, and the strength of the sideband against the depth at the atom](images/fig1_pairs.png)

*__Fig. 45.1. The Raman transition in the lattice light.__ (a) The second beam forms a pair with each of the two lattice beams. The pair of opposite directions transfers two photon momenta and changes the axial level. A red sideband lowers n by one. (b) The strength of the first sideband at the distance from the axis where the lattice has a given depth, for the light and for a microwave.*

Far from the D lines only the vector part of the light shift couples the two hyperfine levels of the ground state. It acts as a magnetic field along the beams. At 1064 nm it is κ = <!--v:kappa-->0.021<!--/v--> times the scalar part that makes the trap. Two beams of crossed linear polarizations let it oscillate at the difference of their frequencies. A second beam with one line 6.8 GHz from the lattice therefore drives |1,−1⟩ → |2,−1⟩ at the Rabi frequency

```math
\Omega_\mathrm{R} = 2 \kappa \frac{\sqrt{U_1 U_2}}{\hbar} \langle 2, -1 | 2 S_z | 1, -1 \rangle = \sqrt{3} \kappa \frac{\sqrt{U_1 U_2}}{\hbar}, \qquad (45.1)
```

with U₁ and U₂ the light shifts by one lattice beam and by that line. For 10 mW in the line this is <!--v:rabi_10-->14<!--/v--> kHz, and for 100 mW <!--v:rabi_100-->45<!--/v--> kHz.

The atoms are where the two lattice beams are in phase. The second beam pairs with both of them, and the coupling is the sum

```math
\hbar \Omega_\mathrm{R} \left(1 + e^{2 i k_\mathrm{t} z}\right) / 2. \qquad (45.2)
```

The first term leaves the axial level as it is and doubles the strength of the carrier. The second term drives the sidebands. With the harmonic length z₀ of the site the transition n → n − 1 has the strength 2k<sub>t</sub>z₀√n Ω_R = <!--v:side-->0.16<!--/v-->√n Ω_R. It falls with the distance from the axis nearly as the depth does (Fig. 45.1b).

## Frequency sweep over the red sidebands

![The share of the atoms of each axial level that one sweep moves to F = 2 against the power of the second beam, that of n = 1 against an error of its frequency for three initial temperatures, and the ratio of the two sides of the carrier in elliptical lattice light](images/fig2_sweeps.png)

*__Fig. 45.2. Atoms transferred by one sweep__ from |1,−1⟩ to |2,−1⟩. (a) From each axial level against the power in the resonant line of the second beam, for sweeps of 2 ms and of 1 ms. (b) From n = 1 against an error of the frequency, for 10 mW, 2 ms and three initial temperatures. (c) The share that the sweep on the red side moves from n = 1 over that on the blue side from n = 0, against the circular part of the lattice light. The sweeps begin 345 or 405 kHz from the carrier. The gray line holds in a field across the fiber, and the gray area covers extinction ratios of 15 dB and more.*

On a wide orbit the lattice is shallower, and its axial frequency falls from 301 kHz on the axis to less than 150 kHz. One sweep of the frequency from 345 to 145 kHz below the carrier passes the sidebands of nearly all the atoms. Its strength is constant between smooth edges. A pulse with the shape of a bell and the same peak moves only <!--v:blackman-->12<!--/v--> percent of the atoms in n = 1.

A sweep of 2 ms with 10 mW moves <!--v:one-->22<!--/v--> percent of n = 1 and <!--v:two_-->33<!--/v--> percent of n = 2 (Fig. 45.2a). The atoms of n = 0 have no red sideband, and fewer than <!--v:none-->0.01<!--/v--> percent of them arrive in F = 2. The smooth edges of the sweep keep its spectrum away from the carrier.

The sweep is wide against the usual errors. A change of the field by 29 mG moves the line by 40 kHz. The ratio of the counts on both sides of the carrier then changes by at most <!--v:ratio_40-->6<!--/v--> percent (Fig. 45.2b). A cloud loaded at 100/15 µK or at 400/60 µK gives <!--v:cold_start-->26<!--/v--> and <!--v:hot_start-->21<!--/v--> percent of n = 1.

## Elliptical lattice light

Light with a circular part shifts |1,−1⟩ and |2,−1⟩ in opposite senses. For the circular part C of the lattice light, between −1 and 1, the line of an atom at the profile p of the mode moves by

```math
\delta_C = \kappa C U p, \qquad (45.3)
```

with U the depth on the axis. This is <!--v:vec_axis-->234<!--/v--> kHz for C = 1. The two sublevels of the clock pair shift alike, and C has little effect on its EIT cooling. With the light held a circular part of 0.1 raises its estimate by <!--v:felt_clock-->1<!--/v--> percent and that of the stretched pair by <!--v:felt_stretched-->42<!--/v--> percent. The field of the coils can cancel most of the second rise ([chapter 29](../29_field_noise/README.md#circular-component-of-the-lattice-light)).

For the reading the shift moves the sidebands on the two sides of the carrier alike. One of them then covers a wider range of frequencies than the other, and the sweep reaches fewer of its atoms.

The ratio of the two sides, from which ⟨n⟩ follows, therefore depends on C (Fig. 45.2c). With the sweep on the carrier it changes by <!--v:ell_15-->6<!--/v--> ± <!--v:ell_15_error-->2<!--/v--> percent at an extinction ratio of 15 dB. At 10 dB it is wrong by a factor of <!--v:ell_10-->1.4<!--/v-->, in a sense that depends on the ellipse. A sweep that begins 60 kHz farther from the carrier reaches most of the missing atoms. The error is then <!--v:ell_wide_10-->11<!--/v--> percent at 10 dB and <!--v:ell_wide_6-->14<!--/v--> ± <!--v:ell_wide_6_error-->4<!--/v--> percent at 6 dB. The carrier shows the shift, because it broadens the line. Wave plates at both ends of the fiber are set for the narrowest carrier.

A field across the fiber removes the error as well. The light then drives |1,−1⟩ → |2,−2⟩ with the strength of Eq. (45.1), and its circular part adds to the field in second order alone ([Appendix G](APPENDIX.md#g-a-field-across-the-fiber)). At 6 dB and in 3 G the line of an atom on the axis moves by <!--v:vec_across-->6<!--/v--> kHz, compared with <!--v:vec_along-->187<!--/v--> kHz.

## The reading

![The spectrum before and after the cooling, and the uncertainty of the share of the excited atoms against the number of atoms](images/fig3_reading.png)

*__Fig. 45.3. The measurement.__ (a) The atoms that a pulse of 0.5 ms with a fixed frequency moves, before and after the cooling. (b) The relative uncertainty of the share P(n ≥ 1) of the excited atoms against the number of atoms, for the design to build now ([chapter 14](../14_polarization/README.md)) with P(n ≥ 1) = <!--v:P1-->0.013<!--/v-->.*

After the cooling the red sidebands nearly vanish from the spectrum, while the blue ones stay (Fig. 45.3a). The measurement compares the two sides. The same sweep above the carrier moves the atoms of n = 0 to n = 1 with the strength of the red transition n = 1 → 0. Its count therefore gives the share of the atoms that one sweep reaches, without a model.

The uncertainty joins the counting of three kinds of runs, on the red sidebands, on the blue ones and far from every line (Fig. 45.3b). It also holds an offset of the frequency by 20 kHz. It leaves out the noise of the camera and the heating by the lattice during the sweep, as in [chapter 43](../43_claims/README.md#two-readings-of-one-cloud). Up to 10⁶ atoms the counts of the few excited atoms set the limit. The train counts four times as many of them.

## Cooling with the same beam

![The mean axial occupation against the cooling time for four powers and against the power for three purities of the light](images/fig4_cooling.png)

*__Fig. 45.4. Cooling by sweeps of the lattice light__ on |1,0⟩ → |2,0⟩, with pumping light near the D2 line between them. (a) ⟨n⟩ against the time at 20 dB, for four powers in the resonant line. (b) ⟨n⟩ after 20 ms against the power for three purities of the pumping light. The open squares hold a lattice that heats by <!--v:heating-->28<!--/v--> quanta per second.*

The sweeps cool when pumping light returns the atoms to F = 1 after each of them. A linearly polarized pump leaves |1,0⟩ dark, as for the pulses near the D2 line. A sweep has to pass the whole range of axial frequencies and lasts between 0.12 and 0.4 ms. The cooling is therefore slower than that by the pulses near the D2 line, which last 18 µs.

With 100 mW in the line ⟨n⟩ falls to <!--v:c100_20_ten-->0.12<!--/v--> after 10 ms and to <!--v:c100_20_end-->0.013<!--/v--> after 20 ms at 20 dB (Fig. 45.4a). Light of 10 dB gives <!--v:c100_10_end-->0.017<!--/v--> after 20 ms. The transition between two sublevels with m = 0 is insensitive to the impurity here as well.

More power does not cool faster, since the time of a sweep and the pumping limit the rate. After 20 ms the sweeps at 100 mW have passed the <!--v:eit_20-->0.023<!--/v--> that the EIT cooling of the clock pair reaches at 20 dB in 10 ms.

The heating of the lattice adds to these values. In a conveyor belt for single atoms the relative phase of the two beams heated at 0.4 mK/s [1], which is <!--v:heating-->28<!--/v--> quanta per second here. After 20 ms it would add <!--v:rise_100-->0.014<!--/v--> at 100 mW and <!--v:rise_20-->0.097<!--/v--> at 20 mW (Fig. 45.4b). The EIT cooling removes a quantum sooner, and the same heating adds <!--v:rise_eit-->0.0035<!--/v--> to it. The lattice light is therefore mainly the light for the measurement. At high power it also cools.

A modulated lattice beam reaches the strength of 100 mW with ξ = 0.5 and β = 1 in Eq. (45.5). A crystal modulator for 9.8 GHz takes 8.3 W of drive for β = 1 at 1064 nm and is rated for 5 W [4]. The reading takes β = 0.42 and 1.5 W.

## Microwave transitions between displaced sites

![The intensity and the circular part of the light of two beams whose polarizations enclose 45 degrees, the atoms that a sweep of a microwave moves, and the mean axial occupation after EIT cooling in such lattices](images/fig5_microwave.png)

*__Fig. 45.5. A microwave as the drive of the sidebands.__ (a) The intensity and the circular part of the lattice light between two beams with polarizations at 45°. (b) The atoms that one sweep on |1,−1⟩ → |2,−2⟩ moves against the Rabi frequency of the microwave. (c) ⟨n⟩ after EIT cooling against the angle, for both pairs on the D2 line in pure light. The lines are fits that grow with the square of the displacement.*

A microwave has a wavelength of 44 mm and transfers no momentum. It still changes the axial level when the two sublevels have their sites at different places, which has cooled cesium atoms in a free lattice [2]. With an angle θ between the linear polarizations of the two lattice beams the light is circular between the maxima of the intensity (Fig. 45.5a). The vector light shift then moves the site of |F, m⟩ by

```math
\delta z = \frac{\kappa g_F m_F \tan \theta}{2 k_\mathrm{t}}, \qquad (45.4)
```

at every distance from the axis alike. At 45° the sites of |1,−1⟩ and |2,−2⟩ lie <!--v:apart-->2.7<!--/v--> nm apart, and the first sideband has <!--v:mw_side-->9<!--/v--> percent of the strength of the carrier.

A sweep of 1 ms at a Rabi frequency of 33 kHz moves <!--v:mw_one-->27<!--/v--> percent of n = 1 (Fig. 45.5b). This needs a microwave field of about 27 mG at the atoms. The strength at the end of a fiber depends on the metal around it and has to be measured there. A wave plate in one lattice beam sets the angle.

The turned lattice also changes the EIT cooling, since the probe and the control then act between displaced sites. At 45° the clock pair reaches <!--v:t_clock_45-->0.019<!--/v--> and the stretched pair <!--v:t_stretched_45-->0.0080<!--/v-->, compared with <!--v:t_clock_0-->0.016<!--/v--> and <!--v:t_stretched_0-->0.0069<!--/v--> for parallel polarizations (Fig. 45.5c).

## Position of the modulator

### In a lattice beam

The whole power of one lattice beam can pass the modulator. A wave plate behind it makes the light of this beam elliptical, with the long axis along the linear polarization of the other beam. No plate moves during a run. The beam has <!--v:arm_power-->12<!--/v--> percent more power than the other one, so that its part along the long axis has the same power and the lattice keeps its depth.

For the ratio ξ of the axes of the ellipse, the index β and the light shift U₁ of the other beam the vector light shift at the atom is

```math
U_\mathrm{v} = 2 \kappa U_1 \xi \left[1 + \cos(2 k_\mathrm{t} z + \beta \sin\omega_\mathrm{m} t)\right] \qquad (45.5)
```

for g<sub>F</sub>m<sub>F</sub> = 1. Its part at the frequency ω<sub>m</sub> of the modulator goes with sin(2k<sub>t</sub>z). It vanishes at the atom and changes its sign there, so that it drives the sidebands and no carrier. A trap whose light vanishes at the atom has shown Raman sidebands without a carrier in the same way [3].

The polarization determines the transitions that the modulator drives (Fig. 45.6b). With two parallel linear polarizations it drives no transition, and with two linear ones at an angle the carrier alone. The lines of the modulated beam also pair with each other. These pairs cancel, since a phase modulation leaves the intensity of a beam constant.

With ξ = <!--v:arm_ratio_axes-->0.34<!--/v--> and β = <!--v:arm_index-->0.42<!--/v--> the sideband is as strong as that of a second beam with <!--v:arm_line-->10<!--/v--> mW in its line. The modulation makes the lattice <!--v:arm_less-->4<!--/v--> percent shallower during the sweep. One sweep of <!--v:arm_ms-->2.6<!--/v--> ms, from 405 to 145 kHz below the middle of the two sidebands, moves <!--v:arm_one-->23<!--/v--> percent of n = 1. The sweep on the blue side moves almost the same share of n = 0.

The constant part of Eq. (45.5) shifts the line of an atom on the axis by <!--v:arm_shift-->78<!--/v--> kHz. It lowers the ratio of the red share to the blue one to <!--v:arm_ratio-->0.97<!--/v--> ± <!--v:arm_ratio_error-->0.01<!--/v-->. The other sense of the ellipse inverts this ratio.

An amplitude modulation of 10 percent brings back a carrier of 5 kHz, which changes the two shares by at most <!--v:arm_imperfect-->1<!--/v--> percent. An ellipse turned by 10° drives it with <!--v:arm_turned_10-->6.4<!--/v--> kHz. In all these cases the sweep on the red side moves fewer than <!--v:arm_false-->0.001<!--/v--> percent of n = 0.

The modulated beam crosses the whole fiber before it meets the atoms, and the birefringence of the fiber changes its polarization. The wave plates are therefore set with the light that leaves the tip near the atoms.

![The power in the lines of a modulated beam for two modulation indices, the atoms that one sweep moves with the modulator in a lattice beam against the ratio of the axes of the ellipse, and the heating by the pattern of the second beam and the lattice against the difference of their frequencies](images/fig6_modulator.png)

*__Fig. 45.6. A modulator in a lattice beam or in the second beam.__ (a) The power in each line of the modulated beam. (b) Atoms transferred by one sweep with the modulator in a lattice beam, against the ratio of the axes of the ellipse of its light. The dotted line is the second beam with 10 mW in its resonant line. (c) The mean axial occupation of an atom that starts in n = 0, after 10 ms in the pattern of the second beam and the lattice beam from above, against the difference of their frequencies. The second beam has <!--v:m_total-->30<!--/v--> mW, of which 9 percent have the polarization of the lattice.*

The ellipse has the circular part <!--v:arm_ratio_axes-->0.34<!--/v--> during the cooling as well. With the cooling light searched for it the estimate of the clock pair changes by at most <!--v:ell_clock-->2<!--/v--> percent. That of the stretched pair at 20 dB is <!--v:ell_minus-->0.0053<!--/v--> or <!--v:ell_plus-->0.011<!--/v-->, depending on the sense of the ellipse, compared with <!--v:ell_zero-->0.0064<!--/v--> in linear light. At the settings of linear light it would be <!--v:ell_held_low-->0.030<!--/v--> and <!--v:ell_held_high-->0.045<!--/v-->.

### In the second beam

A second beam needs less than a tenth of this power, and its modulator can be one with fibers. An index of 1.84 puts the largest possible share of the power, <!--v:m_first-->34<!--/v--> percent, into each first sideband (Fig. 45.6a). The carrier then keeps <!--v:m_carrier-->10<!--/v--> percent.

The second beam has another frequency than the lattice, for example by 110 MHz. Only one of its first sidebands then meets the resonance.

A part of the second beam always has the polarization of the lattice. With the lattice beam from above it forms a pattern that moves at half a wavelength for each period of the beat. At 110 MHz this is 58 m/s, and the mean of the pattern acts on the atoms. An atom in the ground level then gains <!--v:beat_110-->4 × 10⁻⁷<!--/v--> quanta in 10 ms (Fig. 45.6c). A difference near the axial frequency would give it up to <!--v:beat_top-->9<!--/v--> quanta, and one near its double nearly as many.

A part of the lattice beam from above runs back toward this modulator, so that an isolator is needed behind it.

## Second beam from an AOM

In a field across the fiber the two beams also join |1,−1⟩ to |1,0⟩ when their frequencies differ by the Zeeman splitting of a few megahertz. An AOM makes this second beam, and all its power is in one line. The Rabi frequency

```math
\Omega_\mathrm{A} = \frac{\kappa}{\sqrt{2}} \frac{\sqrt{U_1 U_2}}{\hbar} \qquad (45.6)
```

is smaller than that of Eq. (45.1) by √6. A beam of <!--v:alone_mW-->120<!--/v--> mW moves <!--v:alone_one-->36<!--/v--> percent of n = 1 in 2 ms, as 20 mW in the line of the modulator would.

The atoms then have to be counted by their sublevel. With the lattice off and the field along the fiber again, the pump of the cooling light brings <!--v:alone_up-->28<!--/v--> percent of the atoms of |1,0⟩ to F = 2. In pure light |1,−1⟩ stays dark. At 20 dB the wrong component also brings <!--v:alone_wrong_20-->0.8<!--/v--> percent of the atoms of |1,−1⟩ there. This is <!--v:alone_over_20-->6<!--/v--> times the signal of the design to build now. The reading without a modulator thus takes a pump of 30 dB or better.

## Comparison of the three methods

The pulses near the D2 line are fast (Fig. 45.3) and take 0.2 mW in each beam, with a laser of their own. The lattice light needs no further laser, since a modulator at 6.8 GHz in one of its beams makes the line of the pulses. This modulator adds to those of the cooling light. The pulses are slower and take 100 times more power. A microwave takes no light and requires a source, an antenna and turned polarizations.

All three measure the same quantity with different errors. Two of them in one apparatus test each other, as the train and the velocities do in [chapter 43](../43_claims/README.md#two-readings-of-one-cloud).

## References

1. W. Alt, D. Schrader, S. Kuhr, M. Müller, V. Gomer, and D. Meschede, Phys. Rev. A **67**, 033403 (2003).
2. L. Förster, M. Karski, J.-M. Choi, A. Steffen, W. Alt, D. Meschede, A. Widera, E. Montano, J. H. Lee, W. Rakreungdet, and P. S. Jessen, Phys. Rev. Lett. **103**, 233001 (2009).
3. R. Reimann, W. Alt, T. Macha, D. Meschede, N. Thau, S. Yoon, and L. Ratschbacher, New J. Phys. **16**, 113042 (2014).
4. QUBIG GmbH, test data sheet of the resonant phase modulator PM10-NIR, 9.8 GHz.
