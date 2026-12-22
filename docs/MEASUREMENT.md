# Measurements that test the model

[← README](../README.md) · [Limitations](LIMITATIONS.md) · [Sideband thermometry](THERMOMETRY.md) · [Index](INDEX.md)

Each prediction of the study depends on settings and calibrations that an experiment controls. The table pairs each with the measurement that tests it and the decision that measurement informs.

| control or uncertainty | measurement | decision it informs |
|---|---|---|
| size and centering of the guided mode (the model assumes w = 19 µm) | the axial trap frequency by motional sideband spectroscopy, at two lattice powers and at two launch settings including the one of best transmission, and near-field images of both beams | whether the trap depth, ω_z and the Rabi frequencies of the model hold. A change of ω_z at equal delivered power discriminates between mode assumptions |
| two-photon detuning and optical powers at the atoms | the modulator frequencies and the in-fiber powers calibrated independently, and a scan of the two-photon detuning at fixed powers, with a motional observable before and after the cooling pulse | whether the measured width and optimum are those of the narrow resonance (the Fano figure of each chapter) or the effect of a power drift |
| axial field and field noise | the field calibrated on the microwave line \|1,−1⟩ → \|2,−1⟩, which moves by −1.40 MHz/G, and the field noise recorded over the 10 ms of cooling and between calibrations | the shielding that the optimum near zero field needs, or the choice of the optimum at high field. At fixed laser frequencies ⟨n⟩ doubles for a quasi-static noise of <!--v:noise_axial-->25<!--/v--> mG rms along the fiber (chapters 6 and 7, [Limitations](LIMITATIONS.md)). |
| axial state and survival | axial thermometry by the ratio of the Raman sidebands ([sideband thermometry](THERMOMETRY.md)) together with the number of surviving atoms | how much of an apparent cooling could come from the loss of hot atoms or from optical pumping ([below](#selective-loss-and-the-axial-occupation)) |
| radial extent of the cloud | the radial temperature after transport and the atom number in the fiber | which part of the cloud the prediction for an atom on the axis describes (chapters 8 to 10) |

## Selective loss and the axial occupation

The loss of hot atoms lowers ⟨n⟩ of the atoms that remain, without any cooling. Let f be the fraction of the initial sample that is lost. If the remaining atoms keep their axial levels, the population of the ground level obeys

```math
(1 - f) P_{0,\mathrm{final}} \leq P_{0,\mathrm{initial}}. \qquad (1)
```

The lowest ⟨n⟩ that loss alone can leave follows from the measured initial distribution. The atoms are kept from the lowest level up until they make up the fraction 1 − f, the last level in part. A measured ⟨n⟩ below their mean cannot come from the loss alone. Both counts use the same initial sample and both hyperfine levels. The detection efficiency is checked with the cooling light off. The sideband reading is first corrected for the coupling across the core and for the selection of the internal state ([sideband thermometry](THERMOMETRY.md)). The uncertainties of the initial distribution and of f enter the bound.

## Low-field and high-field operating points

The magnetic field along the fiber has two optima. The choice between them is one of engineering ([the analysis](../chapters/07_f1_interference/README.md#high-field-optimum) and [Design choices](DESIGN.md#two-field-configurations)). Two thirds of the photons that the clock pair scatters leave the atom outside it, uncooled. Near zero field (<!--v:track_B_low-->52<!--/v--> to <!--v:track_B_high-->59<!--/v--> mG) a second Λ system cools these atoms where they land, and ⟨n⟩ is lowest. At this optimum <!--v:noise_clause-->a quasi-static field noise of 14 mG rms in each of the three directions doubles ⟨n⟩ at fixed laser frequencies<!--/v-->. This tolerance is a model estimate ([Limitations](LIMITATIONS.md#effects-omitted-from-the-cooling-models)). At <!--v:hf_B-->+30.0 G<!--/v--> the Zeeman energy μ_B B equals the detuning ħΔ of the probe and the control. There the Zeeman shifts bring the tones near the transitions out of the sublevels into which the atoms leak. The cooling light itself returns them to the clock pair ([why](../theory/magnetic_field.md#t23-the-optimum-at-high-field)). ⟨n⟩ is then <!--v:hf_n10-->8.2 × 10⁻³<!--/v-->, which is <!--v:hf_factor-->1.58<!--/v--> times higher. ⟨n⟩ rises by 10 percent when the field moves by <!--v:hf_axial10-->0.6<!--/v--> G. With the tones held, the high field is the better choice when the quasi-static field noise exceeds about <!--v:hf_cross-->12 mG rms in each of the three directions<!--/v-->. These values hold for one atom on the axis. In the moving cloud ⟨n⟩ at high field is <!--v:cloud_high_factor-->1.8<!--/v--> times higher, so that the low field stays the better choice up to a larger noise. An error of 20 mG along the fiber changes ⟨n⟩ of the cloud near zero field by at most <!--v:cloud_held-->12<!--/v--> percent ([chapter 11](../chapters/11_d2_line/README.md#tolerance-to-the-field)). A pump on |1,0⟩ and |1,+1⟩ removes the choice. The cloud then cools at the clock field, to ⟨n⟩ = <!--v:pump_tone_clock_d1-->(2.2 ± 0.1) × 10⁻²<!--/v-->, where a noise of tens of milligauss does not matter ([chapter 12](../chapters/12_pump_laser/README.md#the-magnetic-field)).
