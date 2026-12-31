# The measurement

[← README](../README.md) · [The results](RESULTS.md) · [Limitations](LIMITATIONS.md) · [Index](INDEX.md)

This page follows one run of the experiment, the methods that measure ⟨n⟩ inside the fiber and the conclusions that they allow. It ends with the calibrations on which the predictions depend.

## One run of the experiment

![The outputs of the control system during one run, from the molasses in the lattice to the two counts](../chapters/41_sequences/images/fig1_run.png)

*__Fig. 1. Sequence of one run.__ Each row is an output of the control system, over its largest value. The five windows have times of their own. The loading of the trap before the first window takes a second, which is assumed.*

A run takes <!--v:seq_run-->56<!--/v--> ms after the loading of the trap. The lattice carries the atoms into the core within <!--v:seq_transport-->24<!--/v--> ms, and the cooling light is on for 10 ms. The clock pair can cool as soon as the atoms arrive, while the coils still settle. A laboratory that begins with errors in every parameter finds its settings within ten runs of 10⁴ atoms ([chapter 41](../chapters/41_sequences/README.md)). Every sequence is a table that a control system can read ([format](../chapters/41_sequences/README.md#file-for-the-control-system)). One command follows simulated atoms through such a run, from the molasses to the counts ([testing](TESTING.md#simulation-of-the-experiment)).

## The reading of ⟨n⟩

A Raman pulse from |1,−1⟩ to |2,−1⟩ changes the axial level by one on each of its sidebands. An atom in the axial ground level has no red sideband, so that the ratio of the two sidebands gives ⟨n⟩ (Fig. 2). This ratio gives more weight to the atoms near the axis, and it depends on the cooling itself through a factor from the model. [Chapter 15](../chapters/15_raman_thermometry/README.md) gives the optics, the timing and the uncertainties, and [chapter 30](../chapters/30_thermometry_claims/README.md) the correction in impure light.

![The Raman spectra before and after the cooling on both lines](../chapters/15_raman_thermometry/images/fig2_spectra.png)

*__Fig. 2. The Raman spectra of the two lines.__ The transfer of the pulse against the two-photon detuning, before the cooling (dashed) and after 10 ms (solid). (a) The D2 line with the second tone on the EOM. (b) The D1 line without a pump.*

A train of sixteen pulses on the red sidebands needs no such factor. Light between the pulses keeps the atoms that have changed their hyperfine level away from the next ones. The train counts the atoms above the ground level alike at every distance from the axis (Fig. 3). Three runs give their share within a few percent ([chapter 35](../chapters/35_repeated_pulses/README.md)). The Raman beams can share the optics of a returned cooling beam ([section](../chapters/35_repeated_pulses/README.md#the-raman-beams-and-the-returned-light)).

![The atoms of each axial level that the train counts, against the number of cycles and against the distance from the axis](../chapters/35_repeated_pulses/images/fig2_train.png)

*__Fig. 3. Share of the atoms counted by the train__ (a) against the number of cycles and (b) against the distance from the axis, for each axial level at the start. The dashed line is a single pulse.*

### Pulses with the light of the lattice

![The share of the atoms of each axial level that one sweep moves to F = 2 against the power of the second beam, that of n = 1 against an error of its frequency for three initial temperatures, and the ratio of the two sides of the carrier in elliptical lattice light](../chapters/45_lattice_light/images/fig2_sweeps.png)

*__Fig. 4. Atoms transferred by one sweep of the lattice light__ from |1,−1⟩ to |2,−1⟩. (a) From each axial level against the power in the resonant line of the second beam, for sweeps of 2 ms and of 1 ms. (b) From n = 1 against an error of the frequency, for 10 mW, 2 ms and three initial temperatures. (c) The red side from n = 1 over the blue side from n = 0, against the circular part of the lattice light. The sweeps begin 345 or 405 kHz from the carrier. The gray area covers extinction ratios of 15 dB and more.*

The laser of the lattice can give the pulses of the measurement, so that no second laser near the D2 line is needed. A modulator at 6.8 GHz is in one lattice beam, and a fixed wave plate makes the light of this beam slightly elliptical. The modulation then drives the sidebands and no carrier. A second beam at 1064 nm with the crossed linear polarization gives the same pulses and drives the carrier as well. With 30 mW of it in the core and a third of them in the resonant line one sweep over the red sidebands moves <!--v:ll_one-->22<!--/v--> percent of the atoms in n = 1. Of those in n = 0 it moves fewer than 0.01 percent. A measurement with 10⁵ atoms then gives the share of the excited atoms within <!--v:ll_limit-->10<!--/v--> percent. This leaves out the noise of the camera and the heating by the lattice during the sweep, which runs with a further wait have to give. With a second beam the lattice light has to be linear to 15 dB, or the field has to point across the fiber during the sweep. The same sweeps cool, slower than the other methods, and a microwave can replace them in a lattice of turned polarizations ([chapter 45](../chapters/45_lattice_light/README.md)).

## Second reading and statistical claims

![The reading of five estimators over the true value in 64 simulated apparatus, for the clock pair and the stretched pair, and the share of excited atoms at the addressed sublevel over that of all the atoms](../chapters/43_claims/images/fig3_estimators.png)

*__Fig. 5. The bias and the spread of five estimators__ in 64 simulated apparatus with unknown properties. Each small symbol is one apparatus. The large symbols are medians, with bars that hold 68 percent.*

A second measurement lowers the lattice within 2 ms, so that each axial level becomes a range of velocities. Swept Raman pulses count the atoms in two of these ranges. A known step of the lattice before it excites a known share of the atoms and calibrates the counts. This estimator and the train lie within 3 percent of the true share of excited atoms, without a factor from a model. The ratio of the sidebands gives a value 10 to 14 percent too low.

With 10⁵ atoms both measurements together give this share for the design to build now within <!--v:claim_design-->5<!--/v--> percent, and one of 0.0020 within <!--v:claim_after-->24<!--/v--> percent. [Chapter 43](../chapters/43_claims/README.md) also gives the order of the runs against drifts. For each claim of the experiment it states the number of atoms that it needs and the result that would refute it.

### Selective loss and the axial occupation

The loss of hot atoms lowers ⟨n⟩ of the atoms that remain, without any cooling. Let f be the fraction of the initial sample that is lost. If the remaining atoms keep their axial levels, the population of the ground level obeys

```math
(1 - f) P_{0,\mathrm{final}} \leq P_{0,\mathrm{initial}}. \qquad (1)
```

The lowest ⟨n⟩ that loss alone can leave follows from the measured initial distribution. The atoms are kept from the lowest level up until they make up the fraction 1 − f, the last level in part. A measured ⟨n⟩ below their mean cannot come from the loss alone. Both counts use the same initial sample and both hyperfine levels. The detection efficiency is checked with the cooling light off. The sideband reading is first corrected for the coupling across the core and for the selection of the internal state ([Raman thermometry](../chapters/15_raman_thermometry/README.md)). The uncertainties of the initial distribution and of f enter the bound.

## Calibrations

Each prediction of the study depends on settings that an experiment calibrates. Six measurements test the model.

### Guided mode

![The distribution of the axial frequency over the atoms for four shares of the second mode, and the share that a launched beam gives against its radius](../chapters/19_guided_mode/images/fig4_test.png)

*__Fig. 6. Signatures of the second mode.__ (a) The calculated axial frequencies of the atoms at the start for four shares of LP₀₂ in the lattice beams. (b) The share that a centered Gaussian beam gives against its 1/e² radius at the entry of the fiber. The gray line marks the best coupling into LP₀₁ ([chapter 19](../chapters/19_guided_mode/README.md#tests-of-the-second-mode)).*

The model assumes w = 19 µm. The axial trap frequency by motional sideband spectroscopy tests the depth of the lattice and ω_z, at two lattice powers and at two launch settings. Near-field images of both beams show the size and the centering of the mode. A change of ω_z at equal delivered power distinguishes the possible modes. A part of the light in the LP₀₂ mode spreads ω_z beyond its value on the axis, so that the outer edge of the blue sideband measures it ([chapter 19](../chapters/19_guided_mode/README.md#tests-of-the-second-mode)).

### Polarization purity

The atoms measure the polarization of each beam inside the fiber. Weak light of the returned beam on F = 2 → F′ = 2, without a repumper, keeps in F = 2 only the atoms that it pumps into |2,+2⟩. A σ⁻ share ε of its power excites |2,+2⟩ → |2′,+1⟩, from where half of the decays end in F = 1. Let γ be the rate at which these atoms leave F = 2, and γ₀ the rate at which they start to leave it once the polarization is turned to σ⁻:

```math
\varepsilon = 0.68 \frac{\gamma}{\gamma_0}, \qquad X = -10\log_{10}\varepsilon \text{ dB}
```

The factor accounts for the atoms that fall back into F = 2. It holds on both lines, since σ⁺ light drives |2,+2⟩ only to |3′,+3⟩, which returns every atom. The forward beam is tested in the same way with |2,−2⟩. [Chapter 14](../chapters/14_polarization/README.md#configurations-at-equal-purity) gives the extinction ratio X that each design needs.

### Two-photon detuning and powers

The frequencies of the modulators and the powers in the fiber are calibrated independently. A scan of the two-photon detuning at fixed powers, with ⟨n⟩ measured before and after the cooling, then shows whether the optimum is that of the narrow resonance or the effect of a power drift. [Chapter 41](../chapters/41_sequences/README.md#tuning-procedure) finds the settings from errors in every parameter with scans of the laser power and of the first drive of the EOM.

### Axial field

The microwave line |1,−1⟩ → |2,−1⟩ moves by −1.40 MHz/G and calibrates the field. Its noise is recorded over the 10 ms of cooling and between calibrations. The design to build now tolerates an error of a gauss. The pulses that measure ⟨n⟩ need a field that repeats within about 30 mG ([chapter 45](../chapters/45_lattice_light/README.md)), and the stretched pair one that repeats within 10 mG ([chapter 29](../chapters/29_field_noise/README.md)). Without a pump the optimum near zero field needs a shield, since a quasi-static noise of <!--v:noise_axial-->25<!--/v--> mG rms along the fiber doubles ⟨n⟩ of one atom on the axis.

### Axial state and survival

The ratio of the Raman sidebands gives ⟨n⟩ with a factor from a model ([Raman thermometry](../chapters/15_raman_thermometry/README.md)). Two further measurements need no factor. A train of pulses counts every atom above the ground level ([chapter 35](../chapters/35_repeated_pulses/README.md)). The velocities after a slow lowering of the lattice give the same share, calibrated by a known step of the lattice ([chapter 43](../chapters/43_claims/README.md#calibration-by-a-lattice-phase-step)). The number of surviving atoms shows how much of an apparent cooling could come from the loss of hot atoms.

### Radial extent of the cloud

The radial temperature after the transport and the number of atoms in the fiber determine the part of the cloud that the prediction for one atom on the axis describes.

## Low-field and high-field operating points

![Low-field and high-field operating points](../chapters/07_f1_interference/images/fig8_two_optima.png)

*__Fig. 7. The two optima of the field, for one atom on the axis__ ([chapter 7](../chapters/07_f1_interference/README.md#high-field-optimum)). (a, b) ⟨n⟩ and the population outside the clock pair after 10 ms against the axial field. (c) ⟨n⟩ against time at each optimum. (d) The populations of the leak sublevels. (e, f) ⟨n⟩ against the powers and the two-photon detuning.*

This section concerns light without a pump, as in the model system on the D1 line. The design to build now has a pump, so that the choice below does not arise. Without one the field along the fiber has two optima, and the choice between them depends on the stability of the field ([Design choices](DESIGN.md#two-field-configurations)). Two thirds of the photons that the clock pair scatters leave the atom outside it, uncooled. Near zero field (<!--v:track_B_low-->52<!--/v--> to <!--v:track_B_high-->59<!--/v--> mG) a second Λ system cools these atoms in their own sublevel, and ⟨n⟩ is lowest. At this optimum <!--v:noise_clause-->a quasi-static field noise of 14 mG rms in each of the three directions doubles ⟨n⟩ at fixed laser frequencies<!--/v-->.

At <!--v:hf_B-->+30.0 G<!--/v--> the Zeeman energy μ_B B equals the detuning ħΔ of the probe and the control, and the cooling light itself returns the atoms to the clock pair ([why](../theory/magnetic_field.md#t23-the-optimum-at-high-field)). ⟨n⟩ is then <!--v:hf_n10-->8.2 × 10⁻³<!--/v-->, <!--v:hf_factor-->1.58<!--/v--> times higher, and it rises by 10 percent when the field moves by <!--v:hf_axial10-->0.6<!--/v--> G. The high field is the better choice when the quasi-static field noise exceeds about <!--v:hf_cross-->12 mG rms in each of the three directions<!--/v-->.

These values hold for one atom on the axis. In the moving cloud ⟨n⟩ at high field is <!--v:cloud_high_factor-->1.8<!--/v--> times higher, so that the low field stays the better choice up to a larger noise. An error of 20 mG along the fiber changes ⟨n⟩ of the cloud near zero field by at most <!--v:cloud_held-->12<!--/v--> percent ([chapter 11](../chapters/11_d2_line/README.md#tolerance-to-the-field)). A pump on |1,0⟩ and |1,+1⟩ removes the choice. The cloud then cools at the clock field, to ⟨n⟩ = <!--v:pump_tone_clock_d1-->(2.2 ± 0.1) × 10⁻²<!--/v-->, where a noise of tens of milligauss has little effect ([chapter 12](../chapters/12_pump_laser/README.md#the-magnetic-field)).
