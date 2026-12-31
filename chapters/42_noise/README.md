# 42. Noise and its mitigation

<!-- begin nav -->
[← 41. Experimental sequences](../41_sequences/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [43. Estimators of the axial occupation →](../43_claims/README.md)
<!-- end nav -->

A laboratory has noise in its field, its light and its lattice. The earlier chapters compute what each kind does to one scheme or another. This chapter compares them by the amplitude that raises ⟨n⟩ by half. It then computes the techniques that reduce the critical ones.

Four demands remain. The laser stays within <!--v:tol_laser-->2.3<!--/v--> MHz of its frequency for every scheme. The control and the repumper of the clock pair keep their ratio within <!--v:tol_ratio-->6<!--/v--> percent. The field of the stretched pair repeats within <!--v:tol_field-->9<!--/v--> mG. The relative phase of the two lattice beams stays below <!--v:tol_phase-->−125<!--/v--> dBc/Hz at 300 kHz. Common equipment meets each of them with one technique. None of them needs a magnetic shield ([chapter 39](../39_circular_lattice/README.md#the-field-without-and-with-a-shield)).

## Contributions to the heating

![The amplitude of ten kinds of noise that each scheme tolerates, over that of the most sensitive scheme, with the noise of a laboratory without and with a technique against it](images/fig1_tolerances.png)

*__Fig. 42.1. Tolerance of each scheme.__ The amplitude at which the estimate of ⟨n⟩ ([chapter 32](../32_free_tones/APPENDIX.md#a-the-estimate)) rises by half, over that of the most sensitive scheme, which the row names. Open symbols with an arrow tolerate more than the largest amplitude computed. The gray arrows lead from the noise of a laboratory without the technique to that with it. Both values are assumed ([Appendix A](APPENDIX.md#a-the-assumed-laboratory)).*

The critical noise differs from scheme to scheme (Fig. 42.1). A slow error of the field up to 20 mG has an effect on the stretched pair alone. Raman pulses on |1,−1⟩ tolerate it as well, and at 50 mG their ⟨n⟩ is <!--v:pulses_50-->6.7<!--/v--> times higher ([chapter 36](../36_raman_cooling/README.md)). The ratio of two tones has an effect on the clock pair alone, whose control and repumper shift the two-photon resonance in opposite directions ([chapter 32](../32_free_tones/README.md#the-power-of-each-tone)). A change of all powers by 10 percent changes no scheme by half. In the light of one EOM a drift of the coupling at the far end of the fiber changes the returned beam alone. ⟨n⟩ of the clock pair has then risen by a quarter at −<!--v:back_less-->6<!--/v--> and at +<!--v:back_more-->9<!--/v--> percent ([chapter 24](../24_tolerances/README.md#tuning-parameters-of-the-light)).

The Raman pulses on |1,−1⟩ reach the lowest ⟨n⟩. The noise of the lattice heats every scheme by the same number of quanta per second, so that it shows first in these pulses. For EIT cooling the noise of the lattice may be higher by <!--v:louder-->5 to 9<!--/v--> dB.

## Magnetic field of the power line

![The mean axial occupation of the stretched pair against the phase of the power line at the start of the cooling, and against its amplitude with and without a trigger](images/fig2_mains.png)

*__Fig. 42.2. The stretched pair in a field at 50 Hz.__ The values come from the estimate of Fig. 42.1. (a) ⟨n⟩ against the phase of the power line at the start of the 10 ms of cooling. (b) ⟨n⟩ against the amplitude, without a trigger, with a trigger at the best phase and with a coil that cancels nine tenths of the field. The dashed line is a steady field.*

The field of the power line passes through half a period while the atoms cool. Without a trigger each run meets another phase, and ⟨n⟩ rises by half at <!--v:tol_mains-->16<!--/v--> mG. A trigger on the power line starts every run at the same phase. At <!--v:best_deg-->225<!--/v-->° the field passes through zero in the last milliseconds of the cooling, which determine ⟨n⟩. The pair then reaches <!--v:trigger_10-->0.0040<!--/v--> in a field of 10 mG, compared with <!--v:steady-->0.0040<!--/v--> without the field, and ⟨n⟩ rises by half at <!--v:tol_trigger-->31<!--/v--> mG (Fig. 42.2b).

A trigger needs no further part. A coil with a synthesizer at 50 Hz can also cancel the field where the atoms are. With a tenth of the field left ⟨n⟩ is <!--v:cancel_100-->0.0047<!--/v--> even at 100 mG and at any phase. The atoms calibrate both. The transition of the stretched pair moves by 1.4 kHz/mG, so that its line at several phases gives the field of the power line.

## Two beams from one laser

![The mean axial occupation against the linewidth of the beat of probe and control, and the phase noise that a common laser leaves between two paths](images/fig3_phase.png)

*__Fig. 42.3. The relative phase of two beams.__ (a) ⟨n⟩ against the linewidth of the beat of the probe and the control. (b) The noise of the relative phase of two beams from one laser at 300 kHz, against the difference of their paths, for three linewidths of the laser. In the gray region it heats the atoms of the lattice.*

The dark state needs a fixed phase between the probe and the control. When this phase diffuses, the beat of the two beams has a linewidth. A linewidth of 1 kHz raises ⟨n⟩ by <!--v:beat_1_clock-->6<!--/v--> and <!--v:beat_1_stretched-->11<!--/v--> percent, and one of <!--v:tol_beat-->4.6<!--/v--> kHz raises that of the stretched pair by half (Fig. 42.3a). Two lasers without a lock are far above this, and a phase lock brings them below it. Two beams from one laser through separate fibers stay far below it without a lock.

One laser for both lattice beams removes its phase noise in the same way, up to the difference d of the two paths. With the linewidth w of the laser

```math
\mathcal{L}(f) = \frac{2 w}{\pi f^2} \sin^2\left(\frac{\pi f d}{c}\right) \qquad (42.1)
```

is left at the frequency f. At 300 kHz a laser of 10 kHz stays below −120 dBc/Hz for paths that differ by less than <!--v:path_10-->1.2<!--/v--> m, and one of 100 kHz for less than <!--v:path_100-->0.4<!--/v--> m (Fig. 42.3b). The paths count up to the atoms, so that half the length of the fiber and the delay of every optical fiber before it enter. A piece of fiber in the shorter arm makes them equal.

## Order of the techniques

The first technique is a common origin, which needs no further device (Fig. 42.1). One laser gives both beams of a pair, one clock drives every synthesizer, and equal paths carry the beams. This removes the phase noise of the laser and the drift of the two-photon frequency.

The second is the choice of the scheme for the weakest point of the laboratory. The field has little effect on the clock pair and on the pulses on |1,0⟩, and the ratio of the powers has little effect on the stretched pair.

The third is a control loop where a slow drift remains. The laser needs a lock to a line of rubidium. The two powers that shift the resonance of the clock pair take one control loop each, and the lattice one at its AOMs. A control loop acts below its bandwidth, so that the noise at 300 and 600 kHz has to be low in the laser and the synthesizers themselves.

The fourth is the timing. A trigger on the power line and a calibration of the field between the runs hold the stretched pair. In a memory two echo pulses remove what is constant during the storage ([chapter 39](../39_circular_lattice/README.md#the-storage-of-a-light-pulse)). The order of the runs removes what drifts between them.

The [appendix](APPENDIX.md) gives the assumed laboratory and the model of each noise, and the [validation](VALIDATION.md) the tests.
