# Implementations

[← README](../README.md) · [Applications](APPLICATIONS.md) · [Design choices](DESIGN.md) · [Index](INDEX.md)

The scheme of this study can be built in several ways. This page goes through the parts of the setup one after the other. It says what each choice changes in the cooling, what it takes in the laboratory and which chapter computes it.

## Configurations of the cooling light

![The mean axial occupation of eight ways to build the setup in light of three purities, and what each adds to the laboratory](../images/implementations.png)

*__Fig. 1. Ways to build the setup.__ ⟨n⟩ of the moving cloud between 7 and 10 ms from 200/30 µK, in pure light and at extinction ratios of 20 and 10 dB, with settings optimized for each. Each row names what it adds to the design to build now.*

The first row is the design to build now. It takes the 780 nm laser of the laboratory, one electro-optic modulator (EOM), one acousto-optic modulator (AOM) and one pair of coils. The fiber, the lattice and the detection stay the same in every row.

Wave plates give the lattice circular light, and a second pair of coils gives the stretched pair its field. A second EOM gives each beam its own light. Every tone is then free, and no light returns. Raman pulses read ⟨n⟩ and lower it further, from a second laser or from the lattice light with its own EOM.

## The light

One laser with an EOM and an AOM makes all the tones of the design ([modulators](MODULATORS.md)). The probe is a sideband that returns through the fiber, so that the coupling of the returned light decides the result ([chapter 16](../chapters/16_light_powers/README.md)).

Two EOMs, one for each beam, make independent tones from the same laser ([chapter 33](../chapters/33_aom_light/README.md#electro-optic-modulator-in-each-beam)). The second beam then enters at the other end of the fiber. AOMs alone make the same tones, with one of them in the gigahertz range. ⁸⁵Rb takes five AOMs for its four tones, and the same vapor gives 2.6 times more of its atoms ([chapter 33](../chapters/33_aom_light/README.md#both-isotopes-from-the-same-vapor)). All radio-frequency sources share a clock ([chapter 33](../chapters/33_aom_light/README.md#noise)).

A laser at 795 nm gives the D1 line. The dark state scatters less there, so that one probe cools <!--v:od_more-->12<!--/v--> times more atoms ([chapter 26](../chapters/26_optical_depth/README.md)). One more tone far from resonance then brings the clock pair to <!--v:free_d1_shifted-->0.0049<!--/v--> ([chapter 34](../chapters/34_cooling_channels/README.md#light-shift-by-a-further-tone)).

Raman pulses take a second laser at 781.25 nm, about 500 GHz from the D2 line, or the light of the lattice ([chapter 45](../chapters/45_lattice_light/README.md)). An EOM or the two arms of the AOM light make its second frequency, and its beams share the path of the cooling light ([chapter 35](../chapters/35_repeated_pulses/README.md#the-raman-beams-and-the-returned-light)).

## The lattice

The lattice at 1064 nm uses strong and cheap lasers and scatters 1.9 photons per second. It repels the excited atoms and mixes their sublevels, which a field of about 10 G undoes ([chapter 28](../chapters/28_lattice_map/README.md)). Circular light removes the mixing and the light shift of the clock pair ([chapter 39](../chapters/39_circular_lattice/README.md)).

![The mean axial occupation of both pairs on the D2 line over the wavelength and the power of the lattice, and the atoms that end in the axial ground level](../images/lattice.png)

*__Fig. 2. Lattices of other wavelengths and powers.__ ⟨n⟩ between 7 and 10 ms of (a) the clock pair with the second EOM tone and (b) the stretched pair, both on the D2 line. (c) The share of a thermal cloud at 200/30 µK that ends in the axial ground level of the clock pair ([chapter 28](../chapters/28_lattice_map/README.md)).*

With the light optimized in each lattice ⟨n⟩ of the clock pair falls from <!--v:lat_at_0.5_d2c-->0.015<!--/v--> at 1064 nm to <!--v:lat_nm_852_d2c-->0.011<!--/v--> at 852 nm for the same depth, which needs a third of the power there. It takes another laser, other dichroic mirrors and a fiber with low loss there.

The two lattice beams can differ in frequency. The lattice then moves and carries the atoms from the molasses into the fiber. A difference of 1.3 MHz moves it at 0.7 m/s, which keeps the atoms cold when a surface reflects a small part of one beam ([chapter 20](../chapters/20_transport/README.md#stray-reflection-of-a-lattice-beam)). The same control lowers the lattice in free fall for the release of [chapter 40](../chapters/40_uses/README.md#release-and-interferometers).

## The fiber

The core sets the power of the lattice, the number of atoms and the optical depth. For one lattice depth the power grows as w², with w the radius of the mode (Fig. 3a). The light, the lattice and the cloud then scale together, so that the cooling keeps its settings.

![The power of the lattice, the atoms that it captures and their optical depth against the radius of the guided mode](../images/fiber.png)

*__Fig. 3. The radius of the guided mode__ at the lattice depth of this study. (a) The power per lattice beam, with fibers that have held cold atoms [1, 2]. (b) The atoms that the lattice captures from the molasses of the laboratory at three heights above the tip, over those of this study. (c) The optical depth of these atoms in the core.*

A smaller mode gives each atom more optical depth, as 1/w². Its lattice also widens faster above the tip and captures fewer atoms, and the two nearly cancel. With the molasses 7 mm above the tip the present mode of 19 µm is at the maximum (Fig. 3c). A mode of 12 µm would reach 90 percent of it from a height of 3 mm, with 0.2 W per beam in place of 0.5 W. More optical depth therefore takes more atoms from the molasses, whatever the core. Whether a cloud in a smaller mode cools as well is [an open question](OPEN_QUESTIONS.md#8-another-core-or-a-flat-lattice).

The polarization inside the core matters more for the cooling than the loss. With optimized light ⟨n⟩ of the clock pair rises from <!--v:eq_d2_clock_eom_pure-->0.016<!--/v--> to <!--v:eq_d2_clock_eom_20-->0.023<!--/v--> at 20 dB and to <!--v:eq_d2_clock_eom_10-->0.053<!--/v--> at 10 dB ([chapter 14](../chapters/14_polarization/README.md#every-configuration-optimized-alike)). In a field of 25 G it ends at <!--v:fair_dB20_ch-->0.015<!--/v--> and <!--v:fair_dB10_ch-->0.028<!--/v--> there. The atoms can measure it ([measurements](MEASUREMENT.md#polarization-purity)). Fibers with a low birefringence, short and without bends, keep it best.

A second guided mode adds to it. One percent of the light in LP₀₂ raises ⟨n⟩ of the design to build now from <!--v:fair_ideal_cn-->0.016<!--/v--> to <!--v:fair_lp1_cn-->0.020<!--/v-->, with the light optimized for it ([chapter 19](../chapters/19_guided_mode/README.md)).

## The field and its control

The clock pair works at 2 to 7 G and tolerates an error of a gauss. At 25 G impure light heats it less, and it tolerates <!--v:high_bears-->0.3<!--/v--> G ([chapter 14](../chapters/14_polarization/README.md#the-field-as-a-remedy)). The memory asks for a field that is even within a milligauss along the cloud. The stretched pair needs 29 to 50 G that repeat within 10 mG, from a supply that holds its current to 2 × 10⁻⁴ ([chapter 17](../chapters/17_stretched_pair/README.md#tolerances)).

## The control system

![The outputs of the control system during one run with the train, and one cycle of it](../chapters/35_repeated_pulses/images/fig1_sequence.png)

*__Fig. 4. The sequence of a run.__ (a) The outputs of the control system after the cooling, during the measurement of ⟨n⟩. (b) One cycle of its train of pulses ([chapter 35](../chapters/35_repeated_pulses/README.md)).*

The cooling itself is one switch. Its tones are constant, so that the control system only turns them on. A ramp of the light lowers ⟨n⟩ further ([chapter 38](../chapters/38_changing_light/README.md)). The thermometry needs timed pulses, with steps of a microsecond and a phase that stays fixed from pulse to pulse ([chapter 35](../chapters/35_repeated_pulses/README.md)). A programmable logic array with direct digital synthesizers gives both.

## Sealed fiber

The European project CRYST³ aims at cold atoms hermetically sealed inside a microstructured fiber, for compact quantum sensors [3]. One laser, two modulators and continuous light suit such a device. No beam may enter from the side, and none of the schemes of this study needs one. The length of the fiber then replaces the vacuum chamber, and the number of atoms that enter the core becomes the first quantity to improve.

## Other traps

The same tones cool atoms elsewhere. In a free-space lattice or a tweezer the cooling light is wider than the trap, so that every atom sees the same intensity. The clock pair of the D1 line would then end at <!--v:use_wide-->0.0033<!--/v--> without a further tone, against <!--v:free_d1_bare-->0.015<!--/v--> in the guided light ([chapter 34](../chapters/34_cooling_channels/APPENDIX.md#d-cooling-light-wider-than-the-lattice)). EIT cooling runs in arrays of thousands of tweezers [4]. At a nanofiber two guided beams from the same end extended the storage of cesium atoms from 50 to 131 ms with a few hundred picowatts [5]. The kick of two photons along the fiber then has to come from the transverse structure of the guided light. In the hollow core the beams come from opposite ends, which gives the largest kick along the axis.

## References

1. M. Xin, W. S. Leong, Z. Chen, and S.-Y. Lan, Phys. Rev. Lett. **122**, 163901 (2019).
2. Y. Wang, S. Chai, T. Billotte, Z. Chen, M. Xin, W. S. Leong, F. Amrani, B. Debord, F. Benabid, and S.-Y. Lan, Phys. Rev. Research **4**, L022058 (2022).
3. CRYST³, EU project 964531, [cryst3.com](https://www.cryst3.com).
4. N.-C. Chiu *et al.*, Nature **646**, 1075 (2025).
5. L. Pache, A. Glicenstein, P. Schneeweiss, J. Volz, A. Rauschenbeutel, and R. Pennetta, [arXiv:2605.13387](https://arxiv.org/abs/2605.13387) (2026).
