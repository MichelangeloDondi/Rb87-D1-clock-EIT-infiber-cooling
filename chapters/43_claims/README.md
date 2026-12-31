# 43. Estimators of the axial occupation

<!-- begin nav -->
[← 42. Noise and its mitigation](../42_noise/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [44. Tripods and double EIT →](../44_tripods/README.md)
<!-- end nav -->

A measurement gives counts of atoms. A claim needs a value without bias, its interval and the reasons to trust both. This chapter adds a second measurement of the axial ground level, whose errors have other causes than those of the train of [chapter 35](../35_repeated_pulses/README.md). It calibrates this measurement in the experiment itself. It then compares five estimators and gives the order of the runs and the claims that the experiment can make.

The second measurement uses the velocities of the atoms. When the lattice is lowered slowly, each axial level fills a range of speeds of its own, and swept Raman pulses count the atoms in two of these ranges. A known step of the lattice before the lowering excites a known share of the atoms and gives the factor of each count. No model of the cooling or of the pulses enters. In 64 apparatus with unknown properties the result is <!--v:est_step_stretched-->1.01<!--/v--> to <!--v:est_step_clock-->1.03<!--/v--> times the true share of excited atoms, with a spread of <!--v:est_step_width_clock-->2<!--/v--> to <!--v:est_step_width_stretched-->3<!--/v--> percent.

## Reading by band mapping

![The axial speeds of the atoms of four levels after the lattice is lowered, and the share of the atoms that a swept Raman pulse counts against their speed](images/fig1_velocities.png)

*__Fig. 43.1. The levels as velocities.__ (a) The axial speeds of the atoms that began in n = 0 to 3, after the lattice is lowered within 2 ms around the moving atoms. (b) The share of the atoms that the pulses of the two windows count against their speed, with all the Raman light at the atom and with less of it.*

An atom of the level n ends in the Brillouin zone n + 1, between n and n + 1 recoils of a lattice photon ([chapter 40](../40_uses/README.md#release-and-interferometers)). In free space this has given ⟨n⟩ = 0.07 ± 0.04 after EIT cooling [1].

The gaps between the zones close last, so that the ramp has to be slow against them. It has to be fast against the motion across the core, which changes the depth at each atom several times per millisecond. The lower lattice beam stays on as a guide with a quarter of the depth. After <!--v:ramp_ms-->2<!--/v--> ms <!--v:cross-->6.3<!--/v--> percent of the atoms of n = 0 have crossed the edge of their zone, and <!--v:leak-->0.03<!--/v--> percent are faster than 1.6 recoils (Fig. 43.1a).

This guide loses the atoms on the widest orbits. It holds <!--v:held-->55<!--/v--> percent of the cloud, whose share of excited atoms is <!--v:held_over-->1.04<!--/v--> times that of all the atoms. With four times the power it would hold every atom, while <!--v:raised_leak-->0.9<!--/v--> percent of n = 0 would pass 1.6 recoils.

A Raman pulse of two photons from opposite ends is shifted by twice the velocity over the wavelength, 11 kHz for one recoil. Its frequency sweeps over one of two windows of speed within 6 ms and moves the atoms that it passes to F = 2 (Fig. 43.1b). The window from 1.6 to 1.92 recoils counts <!--v:c1-->26<!--/v--> percent of the atoms of n = 1 and <!--v:c0-->0.03<!--/v--> percent of those of n = 0. The window from 2.15 to 5.5 recoils counts <!--v:c2-->70<!--/v--> percent of n = 2 and the levels above it.

In each window a second sweep takes the atoms that move the other way. Half of the Raman light counts nearly the same atoms, so that the place of an atom across the core has no effect. The frequency of the pulses follows the fall of the atoms by 25 kHz per millisecond.

A narrow pulse finds the edge of the first zone at one recoil on both sides, which gives the zero of the velocity and its scale.

## Calibration by a lattice phase step

![The error of the share of the excited atoms with errors of the pulse, of the ramp and of the temperature, for four clouds, with a factor from the simulation and with a step of the lattice](images/fig2_errors.png)

*__Fig. 43.2. One error at a time,__ for four clouds of the study with ⟨n⟩ from <!--v:n_high-->0.016<!--/v--> to 0.0020. (a) The count is divided by the factor of the simulated measurement without errors. (b) The factor comes from a step of the lattice by <!--v:step_rad-->0.2<!--/v--> rad.*

Each window needs a factor, since its pulses miss a part of the atoms of their level. A simulated measurement gives both factors. An error of 0.3 kHz in the frequency of the sweeps then changes the result by <!--v:shift_design-->4<!--/v--> percent and by up to <!--v:shift_after-->17<!--/v--> percent for the coldest cloud (Fig. 43.2a).

The experiment can also measure the factors. A step of the phase of one lattice beam by φ moves every site by φ/2k_t at once, with k_t the wave number of the lattice. An atom of n = 0 is then displaced in its site and leaves the ground level with the probability

```math
A = 1 - \left|\langle 0 | e^{i \varphi \hat{p} / 2 \hbar k_t} | 0 \rangle\right|^2 \approx 1 - e^{-|\alpha|^2}, \qquad |\alpha| = \frac{\varphi}{4 k_t z_0}, \qquad (43.1)
```

with z₀ the harmonic length of the site. A step of <!--v:step_rad-->0.2<!--/v--> rad excites <!--v:added-->25<!--/v--> percent of the atoms. Its size follows from the axial frequency, which the sidebands give, and from the phase of a synthesizer. It turns the populations P_i of the levels 0, 1 and 2 with those above into other ones by known probabilities M_ij. The factor of each window drops out of the ratio of its counts S′ after the step and S before it,

```math
\frac{S'_j}{S_j} = \frac{\sum_i P_i M_{ij}}{P_j}, \qquad j = 1, 2. \qquad (43.2)
```

The two equations are linear in P₁ and P₂, whose sum is P(n ≥ 1). The few counts of n = 0 are subtracted before. For the design to build now ([chapter 14](../14_polarization/README.md)) all the errors of the pulses then stay within <!--v:step_design-->3<!--/v--> percent (Fig. 43.2b). The temperature across the core enters through the mean axial frequency, and a change by 40 µK changes the result by <!--v:step_T-->3<!--/v--> percent. In the coldest cloud the counts of n = 0 set the limit. An error of 0.3 kHz changes them, and the result by <!--v:step_after-->15<!--/v--> percent.

The step has to be fast against the axial period of 3.3 µs. The phase of the radio frequency of an acousto-optic modulator changes within a tenth of a microsecond. The noise of the lattice also displaces the atoms while it is lowered. At −130 dBc/Hz this excites <!--v:shake_130-->0.049<!--/v--> percent of them and at −120 dBc/Hz <!--v:shake_120-->0.49<!--/v--> percent, which runs with a longer ramp measure.

## Five estimators

![The reading of five estimators over the true value in 64 simulated apparatus, for the clock pair and the stretched pair, and the share of excited atoms at the addressed sublevel over that of all the atoms](images/fig3_estimators.png)

*__Fig. 43.3. The bias and the spread of five estimators__ in the 64 apparatus of chapter 35, drawn at random. Each small symbol is one apparatus. The large symbols are medians, with bars that hold 68 percent. The true value is that of the atoms in the addressed sublevel. The last row compares their share P(n ≥ 1) with that of all the atoms.*

A Raman pulse addresses one sublevel. The light that ends the cooling collects most of the atoms there ([chapter 30](../30_thermometry_claims/README.md#the-sequence-of-one-run)). For these atoms two estimators need no factor (Fig. 43.3). The train of pulses gives their share P(n ≥ 1) within <!--v:est_train_width_clock-->2<!--/v--> percent for the clock pair and <!--v:est_train_width_stretched-->5<!--/v--> percent for the stretched pair. The velocities with a step of the lattice give it within <!--v:est_step_width_clock-->2<!--/v--> and <!--v:est_step_width_stretched-->3<!--/v--> percent. Their analysis divides by the <!--v:held_over-->1.04<!--/v--> of the atoms that the guide holds.

The ratio of the sidebands needs a factor from a model, since it depends on the place and on the levels of the atoms. Its reading is <!--v:est_ratio_clock-->0.90<!--/v--> and <!--v:est_ratio_stretched-->0.86<!--/v--> times the true ⟨n⟩, and its spread of <!--v:est_ratio_width_clock-->7<!--/v--> and <!--v:est_ratio_width_stretched-->10<!--/v--> percent remains with any factor. The mean ⟨n⟩ from the train needs one as well, since the train counts an atom in n = 2 once.

The step from the addressed atoms to all of them comes from the model in every case. For the stretched pair it spreads by <!--v:est_every_width_stretched-->10<!--/v--> percent. A result should therefore state the share P(n ≥ 1) of the atoms in the addressed sublevel, and beside it how many atoms this sublevel holds. Both numbers are counted.

## Two readings of one cloud

![The uncertainty of the share of the excited atoms from the train of pulses, from the velocities and from both against the number of atoms, for three clouds](images/fig4_limits.png)

*__Fig. 43.4. Statements supported by a given number of atoms.__ The uncertainty of P(n ≥ 1) from the train, from the velocities with the step and from both, for three clouds. It joins the counting noise, the spread of the factor of each measurement and changes of its background by 5 percent. Below the dashed line zero is excluded at 95 percent.*

The two measurements have different sources of error. The train loses atoms to the mixing of the excited sublevels and counts what its beams scatter. The velocities depend on the ramp and on the edge of the sweep. Their agreement therefore tests what no analysis of one of them can test.

With 10⁵ atoms the mean of both is known within <!--v:both_design-->5<!--/v--> percent for the design to build now. For the stretched pair with a program it is <!--v:both_program-->14<!--/v--> percent and after the pulses <!--v:both_after-->24<!--/v--> percent. A disagreement of more than <!--v:clash-->23<!--/v--> percent between the two readings of the design shows an error that neither list of errors contains, at 95 percent.

Both lists leave out the noise of the camera and the heating by the lattice during the measurement. A lattice that heats by 28 quanta per second, as one of [chapter 45](../45_lattice_light/README.md#cooling-with-the-same-beam) did, adds 0.025 quanta in half of the 1.8 ms of the train. This is more than the design to build now holds. Runs that wait before the measurement give the heating, and their noise adds to that of the others.

## The motion across the core

![The narrow resonance of the clock pair and the red sideband across the core for three light shifts of the pair, and the mean occupation against this shift for the moving cloud and for an atom at rest](images/fig5_tone.png)

*__Fig. 43.5. The design with a further tone.__ (a) The red sideband of an atom and the narrow resonance of the pair across the core for three light shifts S. The gray area is the radial distribution of the atoms. (b) ⟨n⟩ against S, with the frequency of the probe set again for each value. Symbols are moving clouds and lines the estimate. The dotted line marks where [Eq. (34.2)](../34_cooling_channels/README.md#light-shift-by-a-further-tone) is fulfilled.*

The atoms cross the core many times while they cool. The narrow resonance has to stay on their red sideband at every distance from the axis. This takes a light shift S of the two sublevels against each other, which F′ = 3 supplies in the design ([chapter 34](../34_cooling_channels/README.md#the-rate-across-the-core)). A further tone can change S and so test this condition.

The tone has the polarization and the direction of the control. At <!--v:tone_GHz-->3<!--/v--> GHz below the control it raises S, and as far above it lowers S. A second laser can supply it, since it needs no fixed phase. At each power the first drive of the EOM sets the probe again.

For an atom at rest on the axis this compensates the shift. At 20 dB its estimate stays between <!--v:tone_rest_low-->0.018<!--/v--> and <!--v:tone_rest_high-->0.024<!--/v--> (Fig. 43.5b). In the moving cloud the resonance then meets the sideband at one distance from the axis only (Fig. 43.5a). An atom held at <!--v:again_um-->13<!--/v--> µm from the axis reaches <!--v:again_none-->0.014<!--/v--> without the tone and <!--v:again_far-->0.66<!--/v--> with S = <!--v:tone_S_far-->1.6<!--/v--> ω_z. With <!--v:tone_uW_red-->2.2<!--/v--> µW below the control the clouds reach <!--v:tone_red-->0.042<!--/v--> and with <!--v:tone_uW_far-->4.4<!--/v--> µW <!--v:tone_far-->0.086<!--/v-->, compared with <!--v:tone_none-->0.021<!--/v--> without the tone. With <!--v:tone_uW_blue-->1.7<!--/v--> µW above it S vanishes, and they reach <!--v:tone_blue-->0.12<!--/v-->. The lowest ⟨n⟩ of the figure has S = <!--v:tone_S-->0.8<!--/v--> ω_z, where Eq. (34.2) gives <!--v:tone_meet-->0.7<!--/v-->.

A further search holds S at zero with this tone and optimizes every other setting, the field included. The probe and the control then move by −<!--v:free_delta-->0.43<!--/v--> ω_z from the two-photon resonance of the pair. For S = 0 Eq. (34.2) gives −<!--v:free_rule-->0.46<!--/v--> ω_z. The resonance follows the sideband in this light too. In a field of <!--v:free_field-->30<!--/v--> G the clouds reach <!--v:free_none-->0.020<!--/v--> in pure light and <!--v:free_20-->0.022<!--/v--> at 20 dB. Without the tone the lowest values are <!--v:free_own-->0.013<!--/v--> and <!--v:free_own_20-->0.015<!--/v-->, near 25 G.

## Drifts between the runs

![The error of the difference of two settings for five orders of the runs and three kinds of drift](images/fig6_order.png)

*__Fig. 43.6. The order of 240 runs__ that compare two settings. The reading drifts by 20 percent in an hour along a line or as a random walk, or by 10 percent as a wave of 20 minutes. The vertical line is the counting noise alone.*

A comparison of two settings needs only their difference, which a slow drift changes when the settings are measured one after the other. Its rms error is then <!--v:order_first-->5.5<!--/v--> percent of ⟨n⟩ with all three drifts, compared with <!--v:order_noise-->0.8<!--/v--> percent of counting noise (Fig. 43.6). With the two settings in turn the drifts have no effect. Runs at random orders stay within <!--v:order_random-->0.9<!--/v--> percent and remove periods that a fixed order could meet.

## Testable predictions

Each claim needs a number of atoms, and one result would refute it.

1. The atoms cool. P(n ≥ 1) falls from 0.69 to <!--v:P_design-->0.013<!--/v-->, which 10³ atoms show. The count of the survivors excludes a loss of the hot atoms as the cause ([measurements](../../docs/MEASUREMENT.md#selective-loss-and-the-axial-occupation)).
2. ⟨n⟩ lies below 0.25, the lowest value measured so far in a hollow-core fiber. One run shows this. A reading above 0.25 after the tuning refutes the design.
3. ⟨n⟩ has the value predicted for the measured apparatus. Both readings with 10⁵ atoms fix it within <!--v:both_design-->5<!--/v--> percent. With 10 percent less returned light the prediction is <!--v:returned_held-->1.8<!--/v--> times as high in unchanged light, and <!--v:returned_10-->9<!--/v--> percent higher with the tones set again on the two resonances ([chapter 24](../24_tolerances/README.md#tuning-parameters-of-the-light)). The claim holds when the measured and the predicted interval overlap.
4. The dark state cools. With the two-photon frequency 20 kHz away ⟨n⟩ rises by a factor of <!--v:refute-->1.9 to 3.9<!--/v--> at the same powers. Cooling that stays the same refutes the mechanism.
5. The resonance follows the atoms across the core. The tone for S = <!--v:tone_S_far-->1.6<!--/v--> ω_z raises ⟨n⟩ from <!--v:tone_none-->0.021<!--/v--> to <!--v:tone_far-->0.086<!--/v--> at 20 dB. A cloud whose ⟨n⟩ stays the same refutes this.
6. A further step lowers ⟨n⟩ to 0.005 or less. After ten cycles of Raman pulses both readings with <!--v:atoms_after-->10⁴<!--/v--> atoms exclude 0.005 at 95 percent.

The analysis is fixed before the data. The factors and the groups of runs come from the simulated measurement, and one program reads simulated and measured counts. A hidden factor on the counts keeps the choice of the runs free of the expected value.

## References

1. C. Huang, S. Chai, and S.-Y. Lan, Phys. Rev. A **103**, 013305 (2021).
