# Four-tone generation from a single laser

[← README](../README.md) · [Design choices](DESIGN.md) · [The apparatus and the guided mode](APPARATUS.md) · [Index](INDEX.md)

The cooling scheme needs four tones. The probe and the control travel along the fiber in opposite directions. Each ground hyperfine level has a repumper. One laser gives all four through two modulators. A fiber electro-optic modulator (EOM) acts in the forward beam and an acousto-optic modulator (AOM) in the back-reflection ([README, Fig. 2a](../README.md#the-apparatus)). In the design to build now a second drive of the EOM adds a fifth tone, the pump. This page explains how each modulator works and how the model describes them. It is written for readers new to them. The formulas that the code uses are in [Appendix 4](../chapters/04_eom_aom/APPENDIX.md).

## The electro-optic modulator

A fiber EOM guides the light through a waveguide in a lithium niobate crystal, whose refractive index changes in proportion to the applied electric field (the Pockels effect). A radio-frequency voltage V₀ sin(2πf_EOM t) on its electrodes therefore delays the optical phase by β sin(2πf_EOM t). The modulation index is β = πV₀/V_π, where the half-wave voltage V_π is the voltage that delays the phase by π. A phase that oscillates in time is no longer a single frequency. By the Jacobi–Anger expansion, the field leaves the modulator as a comb of sidebands at ν_L + nf_EOM for every integer n. The amplitudes are J_n(β), the Bessel functions of the first kind ([Eq. (A1) of Appendix 4](../chapters/04_eom_aom/APPENDIX.md#a-phase-modulator-sidebands)).

![The sidebands of a phase modulator](../images/modulator_eom.png)

*__Fig. 1. The sidebands of a phase modulator.__ (a) The power fraction J_n(β)² of the carrier and of the first and second sidebands against the modulation index β, with the indices of the two drives in the design to build now (gray). (b) The forward beam of this design, as an instrument of 20 MHz resolution shows it. The carrier is the control. The upper first sidebands of the two drives are the F = 1 repumper and the pump, and the other lines are gray. (c) The comb of a phase modulator driven at 12.5 MHz in my two-photon spectroscopy of the 5S → 6S transition of rubidium ([Rb-5S-6S-analysis](https://github.com/MichelangeloDondi/Rb-5S-6S-analysis)), with one peak for each order k = n + n′ of the pairs of sidebands.*

Four properties follow from the Bessel functions, and each matters for the scheme:

* **The sidebands take their power from the carrier.** The power fractions add up to one, so that the carrier weakens as β grows and vanishes at β = 2.405.
* **The lower and the upper sideband of each order carry the same power.** A phase modulator cannot make one sideband alone. The carrier and the upper first sideband carry the four tones. Chapters 4 to 12 omit the other lines ([Appendix 4](../chapters/04_eom_aom/APPENDIX.md#a-phase-modulator-sidebands)), and the later ones keep them.
* **The index sets the ratio of the sideband to the carrier.** For a small index J₁(β)/J₀(β) ≃ β/2. The ratio grows with β up to the zero of the carrier, so that each ratio corresponds to one index. In this scheme the probe is the upper sideband of the backward beam and the control the carrier of the forward beam. The index therefore sets the probe ratio:

  ```math
  \Omega_p/\Omega_c \simeq (R/3)^{1/2} J_1(\beta)/J_0(\beta),
  ```

  where the factor 1/3 is the ratio of the line strengths of the two transitions in the free atom.
* **The frequency of the sidebands is that of the drive.** The sidebands are spaced by f_EOM, known as well as the synthesizer that drives the modulator. In the design to build now f_EOM is <!--v:light_f1-->7.10<!--/v--> GHz, and the AOM shifts the backward beam by f_A = <!--v:light_shift-->−267<!--/v--> MHz. The probe is the upper sideband of the backward beam. It lies above the control by

  ```math
  f_\mathrm{EOM} + f_A \approx 6.83\ \mathrm{GHz}.
  ```

  This is the ground hyperfine splitting of ⁸⁷Rb. On the D1 line f_EOM is about 7.8 GHz and f_A near −1 GHz.

In a two-photon transition the atom absorbs one photon of each of two sidebands, as in Fig. 1c. The peak of order k therefore collects every pair n + n′ = k. For a pure phase modulation its strength is J_k(2β)². This is the comb of a one-photon transition at twice the index, spaced by f_EOM/2 on the laser axis. There the first peaks stand above the carrier, as J₁(2β)² exceeds J₀(2β)² for 2β above about 1.4.

## The acousto-optic modulator

In an AOM a piezoelectric transducer launches a sound wave of frequency f into a crystal, here <!--v:light_aom-->134<!--/v--> MHz. The sound wave is a grating of the refractive index, of period v_s/f. Here v_s is the speed of sound in the crystal, and the grating moves through the crystal at v_s. Light that crosses the grating at the Bragg angle is diffracted into one order. The light is deflected by twice that angle and shifted in frequency by the drive frequency: up in the order +1, down in the order −1. The shift is the Doppler shift of the reflection from the moving grating. In the picture of quanta, the shift is the energy of the phonon that the photon absorbs or emits. The diffraction efficiency is the fraction of the power sent into the order. This efficiency grows with the radio-frequency power.

![The acousto-optic modulator and the double pass of the back-reflection](../images/modulator_aom.png)

*__Fig. 2. The acousto-optic modulator.__ (a) Bragg diffraction by the sound wave. The order −1 is deflected and shifted down by the drive frequency f from the laser frequency ν_L. (b) The double pass in a cat's eye. The order −1 crosses a quarter-wave plate, and a lens focuses it on a mirror. It returns along the incoming path with the opposite circular polarization, shifted by f_A = −2f. The angles are exaggerated. (c) The power fractions of the returned components with one, two and three drive tones, spaced by Δf and with the amplitude ratio 0.5 to the first. The component k is shifted by −(2f₁ + kΔf).*

In the back-reflection the light passes the AOM twice. A lens one focal length from the AOM focuses the diffracted beam on a mirror in its focal plane. The mirror returns the light through the lens. The lens and the mirror form a cat's eye. The AOM diffracts it again into the same order. The light reaches the fiber again, shifted by

```math
f_A = -2f.
```

In this cat's eye the returning beam retraces the incoming path whatever the drive frequency. Hence f_A can be tuned without realigning the coupling into the fiber. A flat mirror alone would return the light at an angle that changes with f_A, and the back-reflection would leave the mode of the fiber. The AOM itself is aligned to the Bragg angle of its drive. A double pass with a cat's eye returned half of its light when the drive moved by 17 MHz from there (E. A. Donley et al., Rev. Sci. Instrum. **76**, 063112 (2005)). The quarter-wave plate stands in the collimated beam between the AOM and the lens and is crossed twice. It acts as a half-wave plate and returns the light with the opposite circular polarization. The fraction R of the forward power that returns to the atoms is a product of three factors. They are the two diffraction efficiencies, the coupling back into the fiber and the loss along the fiber on the way there and back ([Design choices](DESIGN.md#vertical-fiber)). The model bounds it by R ≤ 0.5, an estimate that awaits the measured efficiencies. The design to build now sits at this bound. With a quarter of the light returned, and the light optimized for it, ⟨n⟩ goes from <!--v:fair_ideal_cn-->0.016<!--/v--> to <!--v:fair_R25_cn-->0.019<!--/v--> ([chapter 16](../chapters/16_light_powers/README.md#the-returned-light)). The polarization at the atoms also depends on the birefringence of the fiber. Wave plates at both ends would compensate it, set by a measurement through the fiber in both directions. The probe is then the shifted upper sideband of the EOM and the F = 2 repumper the shifted carrier ([Design choices](DESIGN.md#back-reflection-and-the-acousto-optic-frequency-shift)).

Several radio-frequency tones on one AOM diffract each into its own beam, at its own frequency and at a slightly different angle. In a double pass each passage can diffract on any of the tones, so that two tones give three backward frequencies and three equally spaced tones give five (Fig. 2c). [Chapter 18](../chapters/18_initial_temperature/README.md) uses two tones to give the probe several two-photon detunings across the core.

The 1064 nm lattice also uses AOMs, one in each beam. They run near 110 MHz. A small difference between their drive frequencies moves the standing wave and carries the atoms into the fiber ([The apparatus and the guided mode](APPARATUS.md#optical-lattice-and-atom-loading)).

## The path of the cooling light

![The path of the cooling light through the modulators and the fiber](../images/optics_path.png)

*__Fig. 3. The path of the cooling light,__ not to scale, for the design to build now. The width of each line follows the logarithm of the power of its tone. The powers assume 85 percent of the light diffracted at each pass of the AOM and 70 percent coupled at each injection into the fiber. The arrowheads give the direction of each beam.*

The 780 nm laser passes an optical isolator and the EOM. Two mirrors set the position and the angle of the beam at the end of the fiber independently. A half-wave and a quarter-wave plate make the forward beam σ⁻ at the atoms, and together they can compensate the birefringence of the fiber. They stand before the dichroic mirror, so that the lattice light stays linear. The dichroic mirrors send the two 1064 nm beams into both ends of the fiber.

Behind the fiber the AOM deflects the beam and shifts it by f_A/2 at each pass. A lens L3 one focal length from the AOM and a mirror M3 in its focal plane form a cat's eye. Each ray returns along the mirror image of its path, so that the back-reflection retraces the incoming beam at any frequency of the AOM. The quarter-wave plate between them, crossed twice, exchanges the circular polarization. Each pass leaves a part of the light undiffracted, and a block stops each of the two parts. Block 1 stands near the focal plane. Without it the forward tones would return unshifted along −z. Block 2 stands between the AOM and the fiber, where the undiffracted light of the second pass goes straight on.

A fraction R of the forward power returns to the atoms. The magnetic field along +z defines σ⁻ and σ⁺. A surface that reflects the control back at its own frequency would add a standing wave. The windows and lenses behind the fiber should therefore be coated and tilted ([chapter 27](../chapters/27_dark_states/README.md#standing-wave-of-the-control)).

For the stretched pair of [chapter 17](../chapters/17_stretched_pair/README.md) the quarter-wave plate behind the AOM is taken out.

Fig. 2c of the README shows the spectra of the two beams of this design, as a scanning Fabry-Perot interferometer with a resolution of 20 MHz would record them. The assumed noise floor is 10⁻⁴ of the forward power.
