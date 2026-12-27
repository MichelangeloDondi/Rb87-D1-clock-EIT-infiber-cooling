# 45. Raman pulses with the light of the lattice

<!-- begin nav -->
[← 44. Tripods and double EIT](../44_tripods/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md)
<!-- end nav -->

The Raman pulses of [chapter 41](../41_sequences/README.md#pulses-from-a-second-laser) take a second laser near the D2 line. The lattice already sends strong light through the same core. This chapter lets it drive the pulses, together with a second beam at 1064 nm that shares its path. The same sweeps read the axial levels and cool them. A microwave can replace the second beam when the polarizations of the lattice are turned.

With <!--v:whole-->30<!--/v--> mW in the core one sweep moves <!--v:one-->22<!--/v--> percent of the atoms in n = 1 to the other hyperfine level. Of those in n = 0 it moves fewer than <!--v:none-->0.01<!--/v--> percent. A measurement with 10⁵ atoms then gives the share of the excited atoms within <!--v:limit_light-->7<!--/v--> percent. For the microwave this uncertainty is <!--v:limit_mw-->6<!--/v--> percent, and for the train of [chapter 35](../35_repeated_pulses/README.md) near the D2 line <!--v:limit_train-->4<!--/v--> percent.

## Two pairs of photons

![The photons of the lattice and of the second beam at the site of an atom, the levels with their first sidebands, and the strength of the sideband against the depth at the atom](images/fig1_pairs.png)

*__Fig. 45.1. The Raman transition in the lattice light.__ (a) The second beam forms a pair with each of the two lattice beams. The pair of opposite directions transfers two photon momenta and changes the axial level. A red sideband lowers n by one. (b) The strength of the first sideband at the distance from the axis where the lattice has a given depth, for the light and for a microwave.*

Far from the D lines only the vector part of the light shift joins the two hyperfine levels of the ground state. It acts as a magnetic field along the beams. At 1064 nm it is κ = <!--v:kappa-->0.021<!--/v--> times the scalar part that makes the trap. Two beams of crossed linear polarizations let it oscillate at the difference of their frequencies. A second beam with one line 6.8 GHz from the lattice therefore drives |1,−1⟩ → |2,−1⟩ at the Rabi frequency

```math
\Omega_\mathrm{R} = 2 \kappa \frac{\sqrt{U_1 U_2}}{\hbar} \langle 2, -1 | 2 S_z | 1, -1 \rangle = \sqrt{3} \kappa \frac{\sqrt{U_1 U_2}}{\hbar}, \qquad (45.1)
```

with U₁ and U₂ the light shifts by one lattice beam and by that line. For 10 mW in the line this is <!--v:rabi_10-->14<!--/v--> kHz, and for 100 mW <!--v:rabi_100-->45<!--/v--> kHz.

The atoms sit where the two lattice beams are in phase. The second beam pairs with both of them, and the coupling is the sum

```math
\hbar \Omega_\mathrm{R} \left(1 + e^{2 i k_\mathrm{t} z}\right) / 2. \qquad (45.2)
```

The first term leaves the axial level as it is and doubles the strength of the carrier. The second term drives the sidebands. With the harmonic length z₀ of the site the transition n → n − 1 has the strength 2k<sub>t</sub>z₀√n Ω_R = <!--v:side-->0.16<!--/v-->√n Ω_R. It falls with the distance from the axis nearly as the depth does (Fig. 45.1b).

## One sweep over the red sidebands

![The share of the atoms of each axial level that one sweep moves to F = 2 against the power of the second beam, and that of n = 1 against an error of its frequency for three initial temperatures](images/fig2_sweeps.png)

*__Fig. 45.2. The atoms that one sweep moves__ from |1,−1⟩ to |2,−1⟩. (a) From each axial level against the power in the resonant line of the second beam, for sweeps of 2 ms and of 1 ms. (b) From n = 1 against an error of the frequency, for 10 mW, 2 ms and three initial temperatures. The lines join the computed points.*

An atom on a wide orbit sees a shallower lattice, and its axial frequency falls from 301 kHz on the axis to less than 150 kHz. One sweep of the frequency from 345 to 145 kHz below the carrier passes the sidebands of nearly all the atoms. Its strength stays constant but for smooth edges. A pulse with the shape of a bell and the same peak moves only <!--v:blackman-->12<!--/v--> percent of the atoms in n = 1.

A sweep of 2 ms with 10 mW moves <!--v:one-->22<!--/v--> percent of n = 1 and <!--v:two_-->33<!--/v--> percent of n = 2 (Fig. 45.2a). The atoms of n = 0 have no red sideband, and fewer than <!--v:none-->0.01<!--/v--> percent of them arrive in F = 2. The smooth edges of the sweep keep its spectrum away from the carrier.

The sweep is wide against the usual errors. A change of the field by 29 mG moves the line by 40 kHz. The ratio of the counts on both sides of the carrier then changes by at most <!--v:ratio_40-->6<!--/v--> percent (Fig. 45.2b). A cloud loaded at 100/15 µK or at 400/60 µK in place of 200/30 µK gives <!--v:cold_start-->26<!--/v--> and <!--v:hot_start-->21<!--/v--> percent of n = 1.

## The reading

![The spectrum before and after the cooling, and the uncertainty of the share of the excited atoms against the number of atoms](images/fig3_reading.png)

*__Fig. 45.3. The measurement.__ (a) The atoms that a pulse of 0.5 ms with a fixed frequency moves, before and after the cooling. (b) The relative uncertainty of the share P(n ≥ 1) of the excited atoms against the number of atoms, for the design to build now with P(n ≥ 1) = <!--v:P1-->0.024<!--/v-->.*

After the cooling the red sidebands nearly vanish from the spectrum, while the blue ones stay (Fig. 45.3a). The measurement compares the two sides. The same sweep above the carrier moves the atoms of n = 0 to n = 1 with the strength of the red transition n = 1 → 0. Its count therefore gives the share of the atoms that one sweep reaches, without a model.

The uncertainty joins the counting of three kinds of runs, on the red sidebands, on the blue ones and far from every line (Fig. 45.3b). It also holds an offset of the frequency by 20 kHz and leaves out the noise of the camera, as in [chapter 43](../43_claims/README.md#two-readings-of-one-cloud). Up to 10⁶ atoms the counts of the few excited atoms set the limit. The train counts four times as many of them.

## Cooling with the same beam

![The mean axial occupation against the cooling time for four powers and against the power for three purities of the light](images/fig4_cooling.png)

*__Fig. 45.4. Cooling by sweeps of the lattice light__ on |1,0⟩ → |2,0⟩, with pumping light near the D2 line between them. (a) ⟨n⟩ against the time at 20 dB, for four powers in the resonant line. (b) ⟨n⟩ after 20 ms against the power for three purities of the pumping light. The open squares hold a lattice that heats by <!--v:heating-->28<!--/v--> quanta per second.*

The sweeps cool when pumping light returns the atoms to F = 1 after each of them. A linearly polarized pump leaves |1,0⟩ dark, as for the pulses near the D2 line. A sweep has to pass the whole range of axial frequencies and lasts between 0.12 and 0.4 ms. The cooling is therefore slower than that by the pulses near the D2 line, which last 18 µs.

With 100 mW in the line ⟨n⟩ falls to <!--v:c100_20_ten-->0.12<!--/v--> after 10 ms and to <!--v:c100_20_end-->0.013<!--/v--> after 20 ms at 20 dB (Fig. 45.4a). Light of 10 dB gives <!--v:c100_10_end-->0.017<!--/v--> after 20 ms. The transition between two sublevels with m = 0 forgives the impurity here as well.

More power does not cool faster, since the time of a sweep and the pumping set the pace. After 20 ms the sweeps at 100 mW have passed the <!--v:eit_20-->0.023<!--/v--> that the EIT cooling of the clock pair reaches at 20 dB in 10 ms.

The heating of the lattice adds to these values. In a conveyor belt for single atoms the relative phase of the two beams heated at 0.4 mK/s [1], which is <!--v:heating-->28<!--/v--> quanta per second here. After 20 ms it would add <!--v:rise_100-->0.014<!--/v--> at 100 mW and <!--v:rise_20-->0.10<!--/v--> at 20 mW (Fig. 45.4b). The EIT cooling removes a quantum sooner, and the same heating adds <!--v:rise_eit-->0.0035<!--/v--> to it. The lattice light is therefore first of all the light for the reading. With enough power it also cools.

## A microwave between displaced sites

![The intensity and the circular part of the light of two beams whose polarizations stand at 45 degrees, the atoms that a sweep of a microwave moves, and the mean axial occupation after EIT cooling in such lattices](images/fig5_microwave.png)

*__Fig. 45.5. A microwave in place of the second beam.__ (a) The intensity and the circular part of the lattice light between two beams with polarizations at 45°. (b) The atoms that one sweep on |1,−1⟩ → |2,−2⟩ moves against the Rabi frequency of the microwave. (c) ⟨n⟩ after EIT cooling against the angle, for both pairs on the D2 line in pure light. The lines are fits that grow with the square of the displacement.*

A microwave has a wavelength of 44 mm and no momentum to give. It still changes the axial level when the two sublevels have their sites at different places, which has cooled cesium atoms in a free lattice [2]. With an angle θ between the linear polarizations of the two lattice beams the light is circular between the maxima of the intensity (Fig. 45.5a). The vector light shift then moves the site of |F, m⟩ by

```math
\delta z = \frac{\kappa g_F m_F \tan \theta}{2 k_\mathrm{t}}, \qquad (45.3)
```

at every distance from the axis alike. At 45° the sites of |1,−1⟩ and |2,−2⟩ stand <!--v:apart-->2.7<!--/v--> nm apart, and the first sideband has <!--v:mw_side-->9<!--/v--> percent of the strength of the carrier.

A sweep of 1 ms at a Rabi frequency of 33 kHz moves <!--v:mw_one-->27<!--/v--> percent of n = 1 (Fig. 45.5b). This needs a microwave field of about 27 mG at the atoms. The strength at the end of a fiber depends on the metal around it and has to be measured there. A wave plate in one lattice beam sets the angle.

The turned lattice also changes the EIT cooling, since the probe and the control then act between displaced sites. The clock pair ends at <!--v:t_clock_45-->0.019<!--/v--> at 45° in place of <!--v:t_clock_0-->0.016<!--/v-->, and the stretched pair at <!--v:t_stretched_45-->0.0080<!--/v--> in place of <!--v:t_stretched_0-->0.0069<!--/v--> (Fig. 45.5c).

## The place of the modulator

![The power in the lines of a modulated beam for two modulation indices, and the atoms that one sweep moves with the modulator in a lattice beam against the phase between its two polarizations](images/fig6_modulator.png)

*__Fig. 45.6. A modulator in the second beam or in a lattice beam.__ (a) The power in each line of a phase-modulated beam for two modulation indices. (b) The atoms of n = 1 that one sweep of 2 ms moves with <!--v:m_total-->30<!--/v--> mW of modulated light, against the phase between the two polarizations of the lattice beam. The dashed line is the second beam.*

A phase modulator at 6.8 GHz makes the resonant line. An index of 1.84 puts the largest possible share of the power, <!--v:m_first-->34<!--/v--> percent, into each first sideband (Fig. 45.6a). The carrier then keeps <!--v:m_carrier-->10<!--/v--> percent. An index of 2.405 empties the carrier and leaves <!--v:m_first_empty-->27<!--/v--> percent in each first sideband.

The second beam has another frequency than the lattice, for example by 110 MHz. Only one of its first sidebands then meets the resonance. The patterns that all its lines form with the lattice light move at 58 m/s or faster, and the atoms see their mean. The carrier can stay, and 1.84 gives the strongest pulses.

The modulator can also stand in a lattice beam, where a part of the light with the crossed polarization passes it. Both first sidebands are then resonant and give opposite momenta. With the phase φ between the two polarizations their couplings add to

```math
\hbar \Omega_\mathrm{R} \left[\cos \varphi + \cos(2 k_\mathrm{t} z + \varphi)\right], \qquad (45.4)
```

which replaces Eq. (45.2). At φ = 0 the red sideband is forbidden and only the carrier is driven. At 90° the carrier vanishes, and the sideband is twice as strong as with the second beam. One sweep then moves <!--v:m_locked-->44<!--/v--> percent of n = 1 (Fig. 45.6b).

Below <!--v:m_equal-->34<!--/v--> degrees the second beam moves more atoms. The paths of the two polarizations therefore need a lock. This place also takes the index of 2.405, because a carrier with the crossed polarization would make the light of the trap elliptical.

## The three ways compared

The pulses near the D2 line are fast and take 0.2 mW in each beam, with a laser of their own. The lattice light needs no further laser, since a modulator at 6.8 GHz makes the second beam from a part of the lattice light. Its pulses are slower and take 100 times more power. A microwave takes no light at all and asks for a source, an antenna and turned polarizations.

All three read the same quantity with different errors. Two of them in one apparatus test each other, as the train and the velocities do in [chapter 43](../43_claims/README.md#two-readings-of-one-cloud).

## References

1. W. Alt, D. Schrader, S. Kuhr, M. Müller, V. Gomer, and D. Meschede, Phys. Rev. A **67**, 033403 (2003).
2. L. Förster, M. Karski, J.-M. Choi, A. Steffen, W. Alt, D. Meschede, A. Widera, E. Montano, J. H. Lee, W. Rakreungdet, and P. S. Jessen, Phys. Rev. Lett. **103**, 233001 (2009).
