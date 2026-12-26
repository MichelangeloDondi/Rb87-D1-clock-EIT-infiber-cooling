# Applications

[← README](../README.md) · [Index](INDEX.md)

In a hollow-core fiber a guided mode overlaps a cold atomic ensemble over millimeters to centimeters. The motion of the atoms limits how well light can be stored and retrieved. This page states what the axial ground level would add to such experiments and what it leaves open.

## Experiments with cold atoms inside hollow-core fibers

Cold atoms inside hollow-core fibers have shown slow light and all-optical switching at low light levels [1]. They have given Lamb–Dicke spectroscopy toward a fiber-based lattice clock [2] and an atom interferometer guided by the fiber [3]. Hyperfine superpositions have been carried over a centimeter and kept for hundreds of milliseconds [4], and light has been stored for more than 50 ms by EIT [5]. Raman sideband cooling to ⟨n⟩ = 0.25 has prepared about 15000 motional Schrödinger cat states [6]. Gray molasses and delta-kick cooling have reached about 1 µK and made the guided interferometer three orders of magnitude more sensitive [7]. Rydberg EIT has been observed with cold atoms [8].

## Comparison with measured Raman sideband cooling

Raman sideband cooling inside a fiber brought ⁸⁵Rb atoms in an 821 nm lattice from ⟨n⟩ = 3.3 to 0.25 in 120 cycles of pulses, at 400 kHz [6]. For a thermal distribution this leaves 20 percent of the atoms outside the axial ground level. In the model of [chapter 36](../chapters/36_raman_cooling/README.md#tests-of-the-model) its long pulses miss the atoms away from the axis, which stay hotter than the sidebands read.

The model of this study treats ⁸⁷Rb atoms in a 1064 nm lattice at 301 kHz on the axis. It predicts that 10 ms of continuous cooling bring them from ⟨n⟩ = 2.5 to <!--v:design_now-->(2.7 ± 0.1) × 10⁻²<!--/v--> on the D2 line ([chapter 13](../chapters/13_second_drive/README.md)) and to <!--v:c10_n10-->1.8 × 10⁻²<!--/v--> on the D1 line ([chapter 10](../chapters/10_trajectories/README.md)). <!--v:design_out-->2.4<!--/v--> and 1.5 percent of the atoms are outside the ground level. The D2 line thus aims a factor of <!--v:design_gain-->9<!--/v--> below the measured value and the D1 line an order of magnitude.

The isotope and the lattice are not those of the experiment. The model follows the 51.7 percent of the thermal distribution that is bound in the inner core, and 97 to 98 percent of them stay trapped ([which atoms](LIMITATIONS.md#cloud-selection-in-chapters-8-to-10)). [Raman thermometry](../chapters/15_raman_thermometry/README.md) would test the prediction for the D2 line with about <!--v:th_atoms_now-->3.6 × 10³<!--/v--> atoms in |1,−1⟩ per point of a spectrum, for a statistical uncertainty of ±<!--v:th_precision-->20<!--/v--> percent.

## Motional populations and spatial confinement

![The probability that all atoms of a register start in the axial ground level, and the ground population and the motional factor of a spin wave against the mean occupation](../images/registers.png)

*__Fig. 1. What the final occupation changes, for thermal distributions.__ (a) The probability that N atoms prepared independently all start in the axial ground level. (b) The population of the ground level, and the motional factor of a spin wave, Eq. (2). The vertical lines mark the occupations of (a).*

An order of magnitude in ⟨n⟩ changes some quantities by orders of magnitude and others by a few percent. For N atoms prepared independently, the probability that all of them start in the axial ground level is

```math
P_\mathrm{all} = P_0^{N}, \qquad P_0 = \frac{1}{1 + \langle n\rangle}. \qquad (1)
```

The improvement therefore grows with the number of atoms that a protocol needs in the ground level together (Fig. 1a). For a register of a hundred atoms the probability is 2 × 10⁻¹⁰ at ⟨n⟩ = 0.25 and 0.17 at ⟨n⟩ = 0.018. The spread of a light shift linear in n narrows with the standard deviation of the occupation, from 0.56 to 0.14.

Quantities set by the position change less, since the lattice already holds each atom deep in the Lamb–Dicke regime. A spin wave written by counter-propagating beams overlaps with the thermal motion by the factor

```math
F = e^{-(2\eta)^2\left(1 + 2\langle n\rangle\right)}. \qquad (2)
```

It rises from 0.75 as loaded to 0.95 (Fig. 1b). What a memory keeps after a storage time also depends on the motion during it. In a harmonic site the spin wave revives at each axial period, and the spread of ω_z across the core damps these revivals.

## Applications of axial cooling

### Motional quantum states

Cat states of the motion have been prepared on thousands of atoms in one mode [6], and squeezed states in free space [9]. The error of the initial state would fall from 20 to 1.5 percent. Imperfect ground-state cooling was one cause that kept the squeezing below its ideal value [9]. The radial motion would remain, since it changes the axial frequency of each atom.

### The atoms as probes of the fiber

After the cooling the atoms read the noise of the guided light where they sit. The cooling is switched off for a wait, and ⟨n⟩ is read from the sideband ratio. Intensity noise of spectral density S heats at twice the axial frequency ν_z [11],

```math
\frac{d\langle n\rangle}{dt} = \pi^{2}\nu_z^{2} S(2\nu_z)\left(\langle n\rangle + \frac{1}{2}\right), \qquad (3)
```

and pointing noise at the axial frequency. From ⟨n⟩ = 0.018 a heating of 0.01 quanta raises the red sideband by half of its value, against 3 percent from 0.25.

### An atom–photon interface in one guided mode

After the cooling 85 percent of the trapped atoms are in |1,−1⟩, the initial state of an EIT memory on the clock pair. Storage in a fiber was limited by differential light shifts and stray fields. The radial profiles of light and atoms lower it by more than a factor of two [5]. [Planned chapters](planned/README.md) address them.

A good memory needs an optical depth of 100 or more, at which it returns at most 91 percent of the light. That takes several 10⁵ atoms, spread over centimeters to stay cold ([chapter 23](../chapters/23_density/README.md#the-optical-depth-of-the-cold-cloud)). The cooling and the memory can use different lines. In cesium an EIT memory reached 92 percent on the D1 line, against 65 percent on the D2 line [15].

### Collective emission along the fiber

Superradiance and subradiance along a waveguide depend on the axial positions of the atoms [14]. On the axis their rms spread falls from 34 nm as loaded to 14 nm, a ninth of the reduced wavelength λ/2π of the D1 line. No multiple of half this wavelength equals the lattice period of 532 nm, so the column has no Bragg order.

### Quantum gases and interferometers in the guided mode

In free space a quantum gas formed in less than 10 ms, starting with EIT cooling in a lattice [10]. The axial motion would start here below the occupation of 0.17 reached there. The radial motion remains, which has been cooled to about 1 µK inside a fiber [7]. For guided interferometers [3, 7] the best start is the question of the [planned chapter on delta-kick cooling](planned/46_delta_kick.md).

## Transfer to other trapping geometries

Chapters 1 to 7 describe one ⁸⁷Rb atom in a site of known depth and field and carry over to a free-space lattice or an optical tweezer. Chapters 8 to 13 add a cloud across a beam of varying intensity. The [planned chapters](planned/README.md) also treat ⁸⁵Rb and Cs.

This work is part of the EU project CRYST³ [13], which aims at cold atoms hermetically sealed inside a microstructured optical fiber for compact quantum sensors. One laser with two modulators and continuous cooling without a sequence of pulses suit such a device ([design choices](DESIGN.md)).

## Experimental steps

![The chain of experimental steps from the atoms above the fiber to the storage of a photon](../images/steps.png)

*__Fig. 2. The experimental steps,__ from the atoms in the lattice above the fiber to the storage of a photon.*

The atoms are trapped above the fiber tip, and their transport into the core is under test ([apparatus](APPARATUS.md)). The number and the temperature of the atoms after the transport set the start of the cooling. Raman sideband spectroscopy then decides whether the axial ground level is reached ([measurements](MEASUREMENT.md)).

On the D1 line the cloud ends <!--v:cloud_factor-->3.4<!--/v--> times above one atom on the axis, from a higher initial temperature. Light and a lattice that vary across the core are expected to cause most of this ([chapter 8](../chapters/08_cloud/README.md#cooling-across-the-core)). Flat profiles address it in the [planned chapters](planned/README.md). Our group studies radial cooling with the control beam in the LP11 and LP21 modes. For a long-lived qubit the field is ramped to <!--v:clock_field2-->3.23<!--/v--> G after the cooling, where the clock pair is insensitive to the field to first order [12]. Its coherence has lasted more than a second on an atom chip [12].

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
