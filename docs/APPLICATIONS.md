# Applications

[← README](../README.md) · [Implementations](IMPLEMENTATIONS.md) · [Index](INDEX.md)

A focused beam overlaps with cold atoms over its Rayleigh length, a millimeter for the mode of this fiber. In a hollow-core fiber the same mode reaches as far as the fiber does. Light and atoms therefore interact over centimeters with little power. This page says what atoms in the axial ground level add to the experiments that use this, and what each of them still lacks.

## What the cooling gives

![The gain of five uses of the cloud over the cloud as loaded, after the cooling and with a further step, and what limits each use then](../chapters/40_uses/images/fig1_uses.png)

*__Fig. 1. Five uses of the cooled cloud.__ The gain over the cloud as loaded, after 10 ms of cooling with one laser and with one further step. An open diamond has this step without the cooling ([chapter 40](../chapters/40_uses/README.md)).*

The axial cooling acts on one of the three motions. Uses that depend on the velocity or on the level along the fiber gain directly. These are motional states, sensors of heating and interferometers. A memory with both beams from one end depends on the motion across the core, and gains from the polarization of the lattice instead.

![The part of the atoms that a pulse transfers and the smallest rate of heating against the mean axial occupation, and the light that a memory returns against the number of atoms](../chapters/40_uses/images/fig4_merit.png)

*__Fig. 2. Three figures of merit.__ (a) The part of the atoms that a π pulse of 20 µs transfers in an interferometer. (b) The smallest rate of heating that 10⁴ atoms resolve with a wait of 100 ms. (c) The largest part of a stored pulse of light that comes back. The gray areas are the clock pair in the light of one laser from 20 to 10 dB, and the dotted lines the lowest ⟨n⟩ measured in a hollow-core fiber [6] ([chapter 40](../chapters/40_uses/README.md#figures-of-merit)).*

The figures of merit respond to the occupation in different ways (Fig. 2). An interferometer has most of its gain at ⟨n⟩ ≈ 0.1. A sensor of heating and an experiment with motional states gain from every further cooling. A memory needs more atoms, and it holds the light longer in circular lattice light.

Cold atoms inside hollow-core fibers have shown slow light and all-optical switching at low light levels [1]. They have given Lamb–Dicke spectroscopy toward a fiber-based lattice clock [2]. The sections below name the experiments closest to each use.

## A memory for light

A pulse of light can be stored as a coherence of two ground sublevels and called back by the control beam. A memory in a fiber connects directly to a fiber network, where it holds a photon until another one arrives. Light has been stored for more than 50 ms in such a fiber, with 3 percent of it returned [5].

After the cooling <!--v:use_home-->98<!--/v--> percent of the atoms wait in |1,−1⟩, the initial state of a memory on the clock pair.

![The returned part of a stored light pulse against the storage time, for the clock pair in linear and in circular lattice light and for the stretched pair](../chapters/39_circular_lattice/images/fig2_storage.png)

*__Fig. 3. The memory in the cooled cloud.__ The light that comes back into the guided mode after a storage time, over that of a pulse returned at once ([chapter 39](../chapters/39_circular_lattice/README.md)).*

In linear lattice light the light that a pulse returns stays above 90 percent of its initial value up to <!--v:use_t_linear-->0.41<!--/v--> ms. Circular light and a field of <!--v:use_zero-->5.25<!--/v--> G extend this to <!--v:use_t_still-->87<!--/v--> ms without a further pulse, and a field <!--v:use_lower-->22<!--/v--> mG lower to <!--v:use_t_best-->142<!--/v--> ms. A field that differs by 1 mG along the cloud leaves <!--v:use_t_1mG-->26<!--/v--> ms ([chapter 39](../chapters/39_circular_lattice/README.md)). Two echo pulses do as much in linear light. Their errors leave atoms in the sublevel from which the light is read. A telecom fiber of 0.2 dB/km loses the same 10 percent within 11 µs.

The part that comes back at once depends on the optical depth. A good memory needs 100 or more, at which it returns at most 91 percent of the light. That takes several 10⁵ atoms, spread over centimeters to stay cold ([chapter 23](../chapters/23_density/README.md#the-optical-depth-of-the-cold-cloud)). The cooling and the memory can use different lines. In cesium a memory reached 92 percent on the D1 line, against 65 percent on the D2 line [15].

What is missing is the number of atoms. In a short cloud coils make the field even enough without a magnetic shield, with <!--v:use_t_held-->110<!--/v--> ms at a gradient of <!--v:use_free_gradient-->1.5<!--/v--> mG/cm. A cloud of centimeters keeps a pulse for <!--v:use_t_long-->27<!--/v--> ms at 1 mG/cm, and more time takes a shield or echo pulses ([chapter 39](../chapters/39_circular_lattice/README.md#the-field-without-and-with-a-shield)).

## Atom interferometers

An atom that falls inside the fiber measures the acceleration along it, close to the wall and to any mass around the fiber. The first interferometer of this kind had a contrast time of tens of microseconds [3]. With gray molasses and a delta kick inside the fiber it reached 20 ms and 1.2 × 10⁻³ m s⁻² Hz<sup>−1/2</sup> [7].

![The distribution of the axial velocities after the release of the atoms, and the part of the atoms that a pulse moves against its duration](../chapters/40_uses/images/fig2_release.png)

*__Fig. 4. The atoms after the release.__ (a) The axial velocities when the lattice is switched off or lowered slowly, and those of a thermal cloud at 1.1 µK. (b) The part of the atoms on the axis that a π pulse of two photons moves ([chapter 40](../chapters/40_uses/README.md)).*

Those methods cool all motions to about 1 µK. EIT cooling followed by a slow release leaves <!--v:use_T_low-->77<!--/v--> nK along the fiber, and a pulse of 20 µs then moves <!--v:use_moved-->93<!--/v--> percent of the atoms on the axis ([chapter 40](../chapters/40_uses/README.md#release-and-interferometers)). The two approaches complement each other, since one acts across the core and the other along it.

What is missing: cooling across the core. Our group studies it with the control beam in the LP11 and LP21 modes. The best release of the atoms for an interferometer is [an open question](OPEN_QUESTIONS.md#11-the-release-of-the-cooled-atoms).

## Motional states and sensors of noise

Schrödinger cat states of the axial motion have been prepared on about 15000 atoms in a fiber at once [6], and squeezed states in free space [9]. Imperfect cooling was one cause that kept the squeezing below its ideal value [9]. The error of the initial state is 20 percent at the lowest ⟨n⟩ measured in a fiber. It would fall to 2.4 percent, and to 0.2 percent with Raman pulses after the cooling. The motion across the core remains and changes the axial frequency of each atom.

The same atoms are a sensor inside the fiber. Intensity noise of spectral density S heats at twice the axial frequency ν_z [11],

```math
\frac{d\langle n\rangle}{dt} = \pi^{2}\nu_z^{2} S(2\nu_z)\left(\langle n\rangle + \frac{1}{2}\right), \qquad (1)
```

and a lattice that shakes heats at ν_z. After a wait of 100 ms one run with 10⁴ atoms resolves −<!--v:use_noise-->133<!--/v--> dB/Hz ([chapter 40](../chapters/40_uses/README.md#a-sensor-of-heating)). Such a measurement tells which part of the noise the fiber itself adds.

What is missing: nothing beyond the cooling and its thermometry. This use can therefore come first.

## Interacting photons

Photons interact when each of them excites an atom to a Rydberg level that blocks its neighbors. Rydberg levels of cold atoms have been excited inside a hollow-core fiber [8]. In a fiber with a core of 60 µm the shift of the level 29S corresponded to an electric field of 2.0 ± 1.3 V/cm at the atoms [8]. Higher levels interact over a longer range and move more in the same field.

What is missing: a measurement of this field in the fiber of the design. The study holds no estimate for this use.

## Clocks and field sensors

The clock pair stores a phase as it stores light. In circular lattice light at <!--v:use_zero-->5.25<!--/v--> G two microwave pulses 50 ms apart read its frequency with a shot noise of <!--v:use_clock-->4.7 × 10⁻¹²<!--/v--> from 10⁴ atoms in one run. Coherent superpositions of ⁸⁵Rb have been carried over a centimeter in a fiber and kept for hundreds of milliseconds [4].

The stretched pair moves by 1.4 kHz/mG and measures the field where the atoms are.

What is missing: a measurement of the shifts by collisions and by the wall of the core.

## Collective emission along the fiber

Superradiance and subradiance along a waveguide depend on the axial positions of the atoms [14]. On the axis their rms spread falls from 34 nm as loaded to 14 nm, a ninth of the reduced wavelength λ/2π of the D1 line. The lattice period of 532 nm is not a multiple of half this wavelength, so that the column has no Bragg order. A lattice at another wavelength could give one.

## Quantum gases in the guided mode

In free space a quantum gas formed in less than 10 ms, starting with EIT cooling in a lattice [10]. The axial motion would start here below the occupation of 0.17 reached there. The motion across the core has been cooled to about 1 µK inside a fiber [7]. Both together lead toward a gas in one dimension over the length of the fiber.

## Motional populations and spatial confinement

![The probability that all atoms of a register start in the axial ground level, and the ground population and the motional factor of a spin wave against the mean occupation](../images/registers.png)

*__Fig. 5. What the final occupation changes, for thermal distributions.__ (a) The probability that N atoms prepared independently all start in the axial ground level. (b) The population of the ground level, and the motional factor of a spin wave, Eq. (3). The vertical lines mark the occupations of (a).*

An order of magnitude in ⟨n⟩ changes some quantities by orders of magnitude and others by a few percent. For N atoms prepared independently, the probability that all of them start in the axial ground level is

```math
P_\mathrm{all} = P_0^{N}, \qquad P_0 = \frac{1}{1 + \langle n\rangle}. \qquad (2)
```

The improvement therefore grows with the number of atoms that a protocol needs in the ground level together (Fig. 5a). For a register of a hundred atoms the probability is 2 × 10⁻¹⁰ at ⟨n⟩ = 0.25 and 0.17 at ⟨n⟩ = 0.018. The spread of a light shift linear in n narrows with the standard deviation of the occupation, from 0.56 to 0.14.

Quantities set by the position change less, since the lattice already holds each atom deep in the Lamb–Dicke regime. A spin wave written by counter-propagating beams overlaps with the thermal motion by the factor

```math
F = e^{-(2\eta)^2\left(1 + 2\langle n\rangle\right)}. \qquad (3)
```

It rises from 0.75 as loaded to 0.95 (Fig. 5b). What a memory keeps after a storage time also depends on the motion during it. In a harmonic site the spin wave revives at each axial period, and the spread of ω_z across the core damps these revivals.

## Comparison with measured Raman sideband cooling

Raman sideband cooling inside a fiber brought ⁸⁵Rb atoms in an 821 nm lattice from ⟨n⟩ = 3.3 to 0.25 in 120 cycles of pulses, at 400 kHz [6]. For a thermal distribution this leaves 20 percent of the atoms outside the axial ground level. In the model of [chapter 36](../chapters/36_raman_cooling/README.md#tests-of-the-model) its long pulses miss the atoms away from the axis, which stay hotter than the sidebands read.

The model of this study treats ⁸⁷Rb atoms in a 1064 nm lattice at 301 kHz on the axis. It predicts that 10 ms of continuous cooling bring them from ⟨n⟩ = 2.5 to <!--v:design_now-->(2.7 ± 0.1) × 10⁻²<!--/v--> on the D2 line ([chapter 13](../chapters/13_second_drive/README.md)) and to <!--v:c10_n10-->1.8 × 10⁻²<!--/v--> on the D1 line ([chapter 10](../chapters/10_trajectories/README.md)). <!--v:design_out-->2.4<!--/v--> and 1.5 percent of the atoms are outside the ground level. The D2 line thus aims a factor of <!--v:design_gain-->9<!--/v--> below the measured value and the D1 line an order of magnitude.

The isotope and the lattice are not those of the experiment. The model follows the 51.7 percent of the thermal distribution that is bound in the inner core, and 97 to 98 percent of them stay trapped ([which atoms](LIMITATIONS.md#cloud-selection-in-chapters-8-to-10)). [Raman thermometry](../chapters/15_raman_thermometry/README.md) would test the prediction for the D2 line with about <!--v:th_atoms_now-->3.6 × 10³<!--/v--> atoms in |1,−1⟩ per point of a spectrum, for a statistical uncertainty of ±<!--v:th_precision-->20<!--/v--> percent.

## Experimental steps

![The chain of experimental steps from the atoms above the fiber to the storage of a photon](../images/steps.png)

*__Fig. 6. The experimental steps,__ from the atoms in the lattice above the fiber to the storage of a photon.*

The atoms are trapped above the fiber tip, and their transport into the core is under test ([apparatus](APPARATUS.md)). The number and the temperature of the atoms after the transport set the start of the cooling. Raman sideband spectroscopy then decides whether the axial ground level is reached ([measurements](MEASUREMENT.md)).

On the D1 line the cloud ends <!--v:cloud_factor-->3.4<!--/v--> times above one atom on the axis, from a higher initial temperature. The cooling light varies across the core and causes most of this. In light as strong at every distance the clock pair with independent tones would end at <!--v:use_wide-->0.0033<!--/v--> in place of <!--v:free_d1_bare-->0.015<!--/v--> ([chapter 34](../chapters/34_cooling_channels/APPENDIX.md#d-cooling-light-wider-than-the-lattice)). Beams with a flat profile would come close to this ([open question](OPEN_QUESTIONS.md#7-cooling-beams-with-a-flat-profile)). Our group studies radial cooling with the control beam in the LP11 and LP21 modes. For a long-lived qubit the field is ramped to <!--v:clock_field2-->3.23<!--/v--> G after the cooling, where the clock pair is insensitive to the field to first order [12]. Its coherence has lasted more than a second on an atom chip [12].

## References

1. M. Bajcsy, S. Hofferberth, V. Balic, T. Peyronel, M. Hafezi, A. S. Zibrov, V. Vuletić, and M. D. Lukin, Phys. Rev. Lett. **102**, 203902 (2009).
2. S. Okaba, T. Takano, F. Benabid, T. Bradley, L. Vincetti, Z. Maizelis, V. Yampol'skii, F. Nori, and H. Katori, Nat. Commun. **5**, 4096 (2014).
3. M. Xin, W. S. Leong, Z. Chen, and S.-Y. Lan, Sci. Adv. **4**, e1701723 (2018).
4. M. Xin, W. S. Leong, Z. Chen, and S.-Y. Lan, Phys. Rev. Lett. **122**, 163901 (2019).
5. W. S. Leong, M. Xin, C. Huang, Z. Chen, and S.-Y. Lan, Phys. Rev. Research **2**, 033320 (2020).
6. W. S. Leong, M. Xin, Z. Chen, S. Chai, Y. Wang, and S.-Y. Lan, Nat. Commun. **11**, 5295 (2020).
7. Y. Wang, S. Chai, T. Billotte, Z. Chen, M. Xin, W. S. Leong, F. Amrani, B. Debord, F. Benabid, and S.-Y. Lan, Phys. Rev. Research **4**, L022058 (2022).
8. M. Langbecker, M. Noaman, N. Kjærgaard, F. Benabid, and P. Windpassinger, Phys. Rev. A **96**, 041402(R) (2017).
9. W. S. Leong, M. Xin, Z. Chen, Y. Wang, and S.-Y. Lan, Phys. Rev. Lett. **131**, 193601 (2023).
10. M. Xin, W. S. Leong, Z. Chen, Y. Wang, and S.-Y. Lan, Nat. Phys. **21**, 63 (2025).
11. T. A. Savard, K. M. O'Hara, and J. E. Thomas, Phys. Rev. A **56**, R1095 (1997).
12. P. Treutlein, P. Hommelhoff, T. Steinmetz, T. W. Hänsch, and J. Reichel, Phys. Rev. Lett. **92**, 203005 (2004); **93**, 219904(E) (2004).
13. CRYST³, EU project 964531, [cryst3.com](https://www.cryst3.com).
14. M. Fasser, L. Ostermann, H. Ritsch, and C. Hotter, Optica Quantum **2**, 397 (2024).
15. Y.-F. Hsiao, P.-J. Tsai, H.-S. Chen, S.-X. Lin, C.-C. Hung, C.-H. Lee, Y.-H. Chen, Y.-F. Chen, I. A. Yu, and Y.-C. Chen, Phys. Rev. Lett. **120**, 183602 (2018).
