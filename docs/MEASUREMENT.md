# Measurements that test the model

[← README](../README.md) · [Limitations](LIMITATIONS.md) · [Raman thermometry](../chapters/15_raman_thermometry/README.md) · [Index](INDEX.md)

Each prediction of the study depends on settings that an experiment calibrates. Six measurements test the model.

### Guided mode

The model assumes w = 19 µm. The axial trap frequency by motional sideband spectroscopy tests the depth of the lattice and ω_z, at two lattice powers and at two launch settings. Near-field images of both beams show the size and the centering of the mode. A change of ω_z at equal delivered power tells the possible modes apart. A part of the light in the LP₀₂ mode spreads ω_z beyond its value on the axis, so that the outer edge of the blue sideband measures it ([chapter 19](../chapters/19_guided_mode/README.md#tests-of-the-second-mode)).

### Polarization purity

The atoms read the polarization of each beam inside the fiber. Weak light of the returned beam on F = 2 → F′ = 2, without a repumper, keeps in F = 2 only the atoms that it pumps into |2,+2⟩. A σ⁻ share ε of its power excites |2,+2⟩ → |2′,+1⟩, from where half of the decays end in F = 1. Let γ be the rate at which these atoms leave F = 2, and γ₀ the rate at which they start to leave it once the polarization is turned to σ⁻:

```math
\varepsilon = 0.68 \frac{\gamma}{\gamma_0}, \qquad X = -10\log_{10}\varepsilon \text{ dB}
```

The factor accounts for the atoms that fall back into F = 2. It holds on both lines, since σ⁺ light drives |2,+2⟩ only to |3′,+3⟩, which returns every atom. The forward beam is tested in the same way with |2,−2⟩. [Chapter 14](../chapters/14_polarization/README.md#every-configuration-at-the-same-purity) gives the extinction ratio X that each design needs.

### Two-photon detuning and powers

The frequencies of the modulators and the powers in the fiber are calibrated independently. A scan of the two-photon detuning at fixed powers, with ⟨n⟩ read before and after the cooling, then shows whether the optimum is that of the narrow resonance or the effect of a power drift. [Chapter 24](../chapters/24_tolerances/README.md#finding-the-settings) finds the settings from errors in every knob with scans of the laser power and of the first drive of the EOM.

### Axial field

The microwave line |1,−1⟩ → |2,−1⟩ moves by −1.40 MHz/G and calibrates the field. Its noise is recorded over the 10 ms of cooling and between calibrations. At fixed laser frequencies ⟨n⟩ doubles for a quasi-static noise of <!--v:noise_axial-->25<!--/v--> mG rms along the fiber, which sets the shielding that the optimum near zero field needs.

### Axial state and survival

The ratio of the Raman sidebands gives ⟨n⟩ with a factor from a model ([Raman thermometry](../chapters/15_raman_thermometry/README.md)). Two further measurements need no factor. A train of pulses counts every atom above the ground level ([chapter 35](../chapters/35_repeated_pulses/README.md)). The velocities after a slow lowering of the lattice give the same share, calibrated by a known step of the lattice ([chapter 43](../chapters/43_claims/README.md#a-known-step-of-the-lattice)). The number of surviving atoms shows how much of an apparent cooling could come from the loss of hot atoms.

### Radial extent of the cloud

The radial temperature after the transport and the number of atoms in the fiber decide which part of the cloud the prediction for one atom on the axis describes.

## Selective loss and the axial occupation

The loss of hot atoms lowers ⟨n⟩ of the atoms that remain, without any cooling. Let f be the fraction of the initial sample that is lost. If the remaining atoms keep their axial levels, the population of the ground level obeys

```math
(1 - f) P_{0,\mathrm{final}} \leq P_{0,\mathrm{initial}}. \qquad (1)
```

The lowest ⟨n⟩ that loss alone can leave follows from the measured initial distribution. The atoms are kept from the lowest level up until they make up the fraction 1 − f, the last level in part. A measured ⟨n⟩ below their mean cannot come from the loss alone. Both counts use the same initial sample and both hyperfine levels. The detection efficiency is checked with the cooling light off. The sideband reading is first corrected for the coupling across the core and for the selection of the internal state ([Raman thermometry](../chapters/15_raman_thermometry/README.md)). The uncertainties of the initial distribution and of f enter the bound.

## Low-field and high-field operating points

![Low-field and high-field operating points](../chapters/07_f1_interference/images/fig8_two_optima.png)

*__Fig. 1. The two optima of the field, for one atom on the axis__ ([chapter 7](../chapters/07_f1_interference/README.md#high-field-optimum)). (a, b) ⟨n⟩ and the population outside the clock pair after 10 ms against the axial field. (c) ⟨n⟩ against time at each optimum. (d) The populations of the leak sublevels. (e, f) ⟨n⟩ against the powers and the two-photon detuning.*

The magnetic field along the fiber has two optima. The choice between them is one of engineering ([Design choices](DESIGN.md#two-field-configurations)). Two thirds of the photons that the clock pair scatters leave the atom outside it, uncooled. Near zero field (<!--v:track_B_low-->52<!--/v--> to <!--v:track_B_high-->59<!--/v--> mG) a second Λ system cools these atoms where they land, and ⟨n⟩ is lowest. At this optimum <!--v:noise_clause-->a quasi-static field noise of 14 mG rms in each of the three directions doubles ⟨n⟩ at fixed laser frequencies<!--/v-->.

At <!--v:hf_B-->+30.0 G<!--/v--> the Zeeman energy μ_B B equals the detuning ħΔ of the probe and the control, and the cooling light itself returns the atoms to the clock pair ([why](../theory/magnetic_field.md#t23-the-optimum-at-high-field)). ⟨n⟩ is then <!--v:hf_n10-->8.2 × 10⁻³<!--/v-->, <!--v:hf_factor-->1.58<!--/v--> times higher, and it rises by 10 percent when the field moves by <!--v:hf_axial10-->0.6<!--/v--> G. The high field is the better choice when the quasi-static field noise exceeds about <!--v:hf_cross-->12 mG rms in each of the three directions<!--/v-->.

These values hold for one atom on the axis. In the moving cloud ⟨n⟩ at high field is <!--v:cloud_high_factor-->1.8<!--/v--> times higher, so that the low field stays the better choice up to a larger noise. An error of 20 mG along the fiber changes ⟨n⟩ of the cloud near zero field by at most <!--v:cloud_held-->12<!--/v--> percent ([chapter 11](../chapters/11_d2_line/README.md#tolerance-to-the-field)). A pump on |1,0⟩ and |1,+1⟩ removes the choice. The cloud then cools at the clock field, to ⟨n⟩ = <!--v:pump_tone_clock_d1-->(2.2 ± 0.1) × 10⁻²<!--/v-->, where a noise of tens of milligauss does not matter ([chapter 12](../chapters/12_pump_laser/README.md#the-magnetic-field)).
