# Applications

[← README](../README.md) · [Implementations](IMPLEMENTATIONS.md) · [Index](INDEX.md)

A focused beam overlaps with cold atoms over its Rayleigh length, a millimeter for the mode of this fiber. In a hollow-core fiber the same mode reaches as far as the fiber does. Light and atoms therefore interact over centimeters with little power. This page gives the gain from atoms in the axial ground level for the experiments that use this, with the requirements and the limit of each one.

## Gain from axial cooling

![The gain of five uses of the cloud over the cloud as loaded, after the cooling and with a further step, and the limit of each use](../chapters/40_uses/images/fig1_uses.png)

*__Fig. 1. Five uses of the cooled cloud.__ The gain over the cloud as loaded, after 10 ms of cooling with one laser at an extinction ratio of 20 dB and with one further step. The step with ten cycles of Raman pulses is computed in pure light. An open diamond has this step without the cooling. The last column names the limit of each use ([chapter 40](../chapters/40_uses/README.md)).*

The axial cooling acts on one of the three motions. Uses that depend on the velocity or on the level along the fiber gain directly. These are interferometers, motional states and sensors of heating. A memory with both beams from one end depends on the motion across the core. It gains from the polarization of the lattice, with or without the cooling.

![The part of the atoms that a pulse transfers and the smallest rate of heating against the mean axial occupation, and the light that a memory returns against the number of atoms](../chapters/40_uses/images/fig4_merit.png)

*__Fig. 2. Three figures of merit.__ (a) The part of the atoms that a π pulse of 20 µs transfers in an interferometer. (b) The smallest rate of heating that 10⁴ atoms resolve with a wait of 100 ms, for one atom in each site. (c) The largest part of a stored pulse of light that comes back. The gray areas are the clock pair in the light of one laser from 20 to 10 dB, and the dotted lines the lowest ⟨n⟩ measured in a hollow-core fiber [6] ([chapter 40](../chapters/40_uses/README.md#figures-of-merit)).*

An interferometer has most of its gain at ⟨n⟩ ≈ 0.1 (Fig. 2a). Experiments with motional states gain from every further cooling, and so does a sensor of heating.

The number of atoms limits all these uses. A memory takes several 10⁵ atoms (Fig. 2c). A sensor of heating works best with about <!--v:use_best_atoms-->2500<!--/v-->, because the atoms of a shared site heat each other. Experiments with motional states lie between the two. With the light optimized for each cloud ⟨n⟩ is <!--v:use_light_ideal-->0.016<!--/v--> for one atom in a site, <!--v:use_light_1e4-->0.022<!--/v--> for 10⁴ atoms and <!--v:use_light_1e5-->0.060<!--/v--> for 10⁵ ([chapter 23](../chapters/23_density/README.md#light-for-several-atoms-in-a-site)).

Cold atoms inside hollow-core fibers have shown slow light and all-optical switching at low light levels [1]. Strontium atoms in an optical lattice in such a fiber have given a spectral line 7.8 kHz wide, with fewer than one atom in a site on average [2]. This is a step toward a lattice clock in a fiber. The sections below name the experiments closest to each use.

## Optical memory

A pulse of light can be stored as a coherence of two ground sublevels and retrieved by the control beam. A memory in a fiber connects directly to a fiber network, where it holds a photon until another one arrives. Light has been stored for more than 50 ms in such a fiber, with 3 percent of it returned [5].

After the cooling <!--v:use_home-->98<!--/v--> percent of the atoms are in |1,−1⟩, the initial state of a memory on the clock pair.

![The returned part of a stored light pulse against the storage time, for the clock pair in linear and in circular lattice light and for the stretched pair](../chapters/39_circular_lattice/images/fig2_storage.png)

*__Fig. 3. The memory in the cooled cloud.__ The calculated light that comes back into the guided mode after a storage time, over that of a pulse returned at once. The atoms are in the axial ground level and at 200 µK across the core. The thin line marks 90 percent ([chapter 39](../chapters/39_circular_lattice/README.md)).*

In linear lattice light the light that a pulse returns stays above 90 percent of its initial value up to <!--v:use_t_linear-->0.41<!--/v--> ms. Circular light and a field of <!--v:use_zero-->5.25<!--/v--> G extend this to <!--v:use_t_still-->87<!--/v--> ms without a further pulse, and a field <!--v:use_lower-->22<!--/v--> mG lower to <!--v:use_t_best-->142<!--/v--> ms. Two echo pulses give a similar time in linear light. Their errors leave atoms in the sublevel from which the light is retrieved. A telecom fiber of 0.2 dB/km loses the same 10 percent within 11 µs.

The part that comes back at once depends on the optical depth. At a depth of 100 the memory returns at most 91 percent of the light, which takes several 10⁵ atoms. The cooling and the memory can use different lines. In cesium a memory reached 92 percent on the D1 line and 65 percent on the D2 line [15].

The number of atoms and the uniformity of the field limit each other. In a short cloud the atoms share sites and heat each other. Coils then make the field uniform enough without a magnetic shield, with <!--v:use_t_held-->110<!--/v--> ms at a gradient of <!--v:use_free_gradient-->1.5<!--/v--> mG/cm. A cloud of centimeters stays cold ([chapter 23](../chapters/23_density/README.md#the-optical-depth-of-the-cold-cloud)). It keeps a pulse for <!--v:use_t_long-->27<!--/v--> ms at 1 mG/cm, and a longer time requires a shield or echo pulses ([chapter 39](../chapters/39_circular_lattice/README.md#the-field-without-and-with-a-shield)).

This use still requires more atoms in the core.

## Atom interferometers

An atom that falls inside the fiber measures the acceleration along it, close to the wall and to any mass around the fiber. The first interferometer of this kind had a contrast time of tens of microseconds [3]. With gray molasses and a delta kick inside the fiber it reached 20 ms and 1.2 × 10⁻³ m s⁻² Hz<sup>−1/2</sup> [7].

![The distribution of the axial velocities after the release of the atoms, and the part of the atoms that a pulse moves against its duration](../chapters/40_uses/images/fig2_release.png)

*__Fig. 4. The atoms after the release.__ (a) The axial velocities when the lattice is switched off or lowered slowly, and those of a thermal cloud at 1.1 µK. (b) The part of the atoms on the axis that a π pulse of two photons moves ([chapter 40](../chapters/40_uses/README.md)).*

Those methods cool the motion across the core to about 1 µK. EIT cooling followed by a slow release leaves <!--v:use_T_low-->75<!--/v--> nK along the fiber. A pulse of 20 µs then moves <!--v:use_moved-->93<!--/v--> percent of the atoms on the axis ([chapter 40](../chapters/40_uses/README.md#release-and-interferometers)). The two approaches complement each other, since one acts across the core and the other along it.

The motion across the core limits this use. One lattice beam is switched off for the release, and the other one guides the atoms with a quarter of the depth. Only <!--v:use_guide-->54<!--/v--> percent of the atoms stay in this guide, and four times its power would hold them all. The pulse has the profile of the mode as well, so that it moves at most <!--v:use_across-->76<!--/v--> percent of a cloud at 200 µK.

This use still requires cooling across the core. Our group studies it with the control beam in the LP₁₁ and LP₂₁ modes. The best release of the atoms for an interferometer is [an open question](OPEN_QUESTIONS.md#11-the-release-of-the-cooled-atoms).

## Motional states and sensors of noise

Schrödinger cat states of the axial motion have been prepared on about 15000 atoms in a fiber at once [6], and squeezed states in free space [9]. Imperfect cooling was one cause that kept the squeezing below its ideal value [9]. Every atom above the ground level is an error of the initial state. For a thermal distribution this is 20 percent of the atoms at the lowest ⟨n⟩ measured in a fiber. In pure light the cooling would leave <!--v:use_above_pure-->1.3<!--/v--> percent, and Raman pulses after it 0.2 percent. At an extinction ratio of 20 dB the cooling would leave <!--v:use_above-->2.0<!--/v--> percent. The motion across the core remains and changes the axial frequency of each atom.

The same atoms are a sensor inside the fiber. Intensity noise of spectral density S heats at twice the axial frequency ν_z [11],

```math
\frac{d\langle n\rangle}{dt} = \pi^{2}\nu_z^{2} S(2\nu_z)\left(\langle n\rangle + \frac{1}{2}\right), \qquad (1)
```

and a displacement of the lattice heats at ν_z. Such a measurement gives the part of the noise that the fiber itself adds.

![The atoms to count for a change of the mean axial occupation against this occupation, and the smallest rate of heating against the number of atoms](../chapters/40_uses/images/fig3_sensing.png)

*__Fig. 5. The cloud as a sensor of heating.__ (a) The atoms to count for a change of ⟨n⟩ by 0.01 equal to the counting error. (b) The smallest rate of heating that one run resolves against its number of atoms, for a cloud of the length of the molasses and for one atom in each site ([chapter 40](../chapters/40_uses/README.md#sensor-of-heating)).*

The number of atoms has an optimum (Fig. 5b). More atoms lower the counting error, and in 10 ms each partner in a site raises <!--v:use_lift-->5<!--/v--> percent of the atoms above the ground level. The best cloud of 1.1 mm holds about <!--v:use_best_atoms-->2500<!--/v--> atoms. One run with a wait of 100 ms then resolves <!--v:use_best_rate-->0.11<!--/v--> quanta per second for displacements of the lattice. Intensity noise moves an atom by two levels at once, and the limit is <!--v:use_best_noise-->0.20<!--/v--> quanta per second or −<!--v:use_noise_best-->123<!--/v--> dB/Hz. One atom in each site would bring 10⁴ atoms to −<!--v:use_noise-->130<!--/v--> dB/Hz.

This use requires the cooling and its thermometry alone. It also takes the fewest atoms and can therefore come first.

## Clocks and field sensors

The clock pair stores a phase as it stores light. In circular lattice light at <!--v:use_zero-->5.25<!--/v--> G two microwave pulses a time T apart measure its frequency ν. At full contrast N atoms resolve

```math
\frac{\delta\nu}{\nu} = \frac{1}{2\pi\nu T N^{1/2}}, \qquad (2)
```

in one run, <!--v:use_clock-->4.7 × 10⁻¹²<!--/v--> for 10⁴ atoms and 50 ms. The coherence of this pair has lasted more than a second on an atom chip [12]. Coherent superpositions of ⁸⁵Rb have been carried over a centimeter in a fiber and kept for hundreds of milliseconds [4]. The closest experiment to a clock in such a fiber is the spectroscopy of ⁸⁸Sr in a lattice that leaves the 689 nm line unshifted [2].

The transition of the stretched pair shifts by 1.4 kHz/mG and measures the field at the atoms. The clock pair keeps its phase because its frequency depends little on the field. The noise of the field limits the time of every pair that measures it.

This use still requires a measurement of the shifts by collisions and by the wall of the core.

## Applications without an estimate

The study computes no figure of merit for the three uses below.

Photons interact when each of them excites an atom to a Rydberg level that blocks its neighbors. Rydberg levels of cold atoms have been excited inside a hollow-core fiber [8]. In a fiber with a core of 60 µm the shift of the level 29S corresponded to an electric field of 2.0 ± 1.3 V/cm at the atoms [8]. Higher levels interact over a longer range and move more in the same field. This field has to be measured first in the fiber of the design.

Strontium atoms in a lattice inside a hollow-core fiber have shown superradiance on a narrow transition into the guided mode, up to 55 times faster than the emission of one atom [16]. Superradiance and subradiance along a waveguide depend on the axial positions of the atoms [14]. On the axis the cooling narrows their rms spread from 34 nm to 14 nm. The lattice period of 532 nm is not a multiple of half the wavelength of the 780 nm light, so that the column has no Bragg order. A lattice at another wavelength could give one.

In free space a quantum gas formed in less than 10 ms, starting with EIT cooling in a lattice [10]. The axial motion would start here below the occupation of 0.17 reached there. The motion across the core has been cooled to about 1 µK inside a fiber [7]. Both together lead toward a gas in one dimension over the length of the fiber.

## Experimental steps

![The chain of experimental steps from the atoms above the fiber to an interferometer and a memory](../images/steps.png)

*__Fig. 6. The experimental steps,__ from the atoms in the lattice above the fiber to an interferometer and a memory. The value of ⟨n⟩ is that of the clock pair with one laser in ideal conditions but for the purity of the light.*

The apparatus was built in the project CRYST³ [13]. The atoms are trapped above the fiber tip, and their transport into the core is under test ([apparatus](APPARATUS.md)). The number and the temperature of the atoms after the transport set the start of the cooling. The Raman sidebands of the uncooled atoms first test the measurement, and those after the cooling show whether the axial ground level is reached ([measurements](MEASUREMENT.md)).

A wait in the dark between the cooling and the measurement then gives the heating by the lattice, a first result with few atoms. The interferometer and the memory follow. They need cooling across the core and more atoms in it.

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
16. S. Okaba, D. Yu, L. Vincetti, F. Benabid, and H. Katori, Commun. Phys. **2**, 136 (2019).
