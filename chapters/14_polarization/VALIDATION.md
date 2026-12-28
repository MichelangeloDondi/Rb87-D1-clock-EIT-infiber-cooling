# Chapter 14 validation

<!-- begin nav -->
[← 13. Optical pumping by a second tone on the EOM](../13_second_drive/README.md) · [14. Polarization purity](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [15. Raman thermometry →](../15_raman_thermometry/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. Two coherent components against an estimate](#a-two-coherent-components-against-an-estimate) · [B. The angles of the ellipses](#b-the-angles-of-the-ellipses) · [C. The trajectories](#c-the-trajectories) · [D. The motion across the core as a wave function](#d-the-motion-across-the-core-as-a-wave-function) · [Reproduction](#reproduction)
<!-- end contents -->

## A. Two coherent components against an estimate

![One atom on the axis with both components coherent and with the opposite one as a further incoherent tone](images/figV1_axis.png)

*__Fig. V14.1. One atom on the axis in the two models.__ ⟨n⟩ after 10 ms at the settings of the clouds, with 12 axial levels. These settings place the narrow resonance on the red sideband away from the axis, so that ⟨n⟩ on the axis is higher than in the chapters before.*

The [optics page](../../docs/OPTICS.md#polarization-purity-at-10-db) adds the opposite component of each tone as a further tone, without the coherence of the two and at the frequencies of pure light. At 30 dB this estimate agrees with the model of this chapter within <!--v:estimate_30-->10<!--/v--> percent. At 20 dB it agrees within <!--v:estimate_20-->12<!--/v--> percent where the field separates the sublevels.

At 10 dB the light shifts of the opposite components matter as well. On the D1 line at high field the estimate gives <!--v:guess_high_10-->0.64<!--/v--> in place of <!--v:model_high_10-->0.30<!--/v-->, and <!--v:followed_high_10-->0.32<!--/v--> once its tones follow these shifts.

Near zero field the estimate misses the coherences that the opposite components create, such as the further Λ system of [Fig. 14.4](README.md#a-further-λ-system-near-zero-field). On the D1 line at 20 dB it gives <!--v:guess_d1_low_20-->0.052<!--/v--> in place of <!--v:model_d1_low_20-->0.075<!--/v-->. On the D2 line at 10 dB it gives <!--v:guess_d2_low_10-->0.072<!--/v-->, where the model gives <!--v:model_d2_low_10-->0.30<!--/v-->.

## B. The angles of the ellipses

![The occupation on the axis at 20 dB over the angles of the ellipses](images/figV2_angles.png)

*__Fig. V14.2. The angles of the two ellipses.__ ⟨n⟩ after 10 ms of one atom on the axis at 20 dB, with each ellipse at 0, 45, 90 and 135 degrees from the polarization of the lattice. On the D1 line only the angle of the returned ellipse moves, since a common rotation changes nothing there.*

On the D2 line without a pump the angles matter most. ⟨n⟩ at 20 dB ranges from <!--v:angle_lo_d2_low-->0.056<!--/v--> to <!--v:angle_hi_d2_low-->0.099<!--/v--> near zero field and from <!--v:angle_lo_d2_high-->0.16<!--/v--> to <!--v:angle_hi_d2_high-->0.40<!--/v--> at high field. With the second tone at the clock field it stays between <!--v:angle_lo_d2_tone-->0.070<!--/v--> and <!--v:angle_hi_d2_tone-->0.087<!--/v-->. The mean over the angles of the clouds lies within <!--v:mean_off-->2<!--/v--> percent of that over every angle.

## C. The trajectories

With pure light the clouds of this chapter repeat those of chapters 11 to 13 in another model, and [`checks.py`](checks.py) compares them. For atoms at rest the trajectories with elliptical light follow the master equation on both lines, near zero field and at the clock field ([`core/test_ensemble.py`](../../core/test_ensemble.py)). On the D1 line the clouds hold 40 radii and 16 axial levels, against 48 and 20 in chapter 12.

## D. The motion across the core as a wave function

![The mean axial occupation against the time of two clouds with their whole motion as a wave function and of the same atoms on classical orbits, and the ratio of the two values](images/figV3_waves.png)

*__Fig. V14.3. Wave functions against classical orbits.__ (a) and (b) ⟨n⟩ of the same atoms from 200/30 µK in pure light. Their whole motion is a wave function in three dimensions (circles), or a classical orbit across the core with quantum states along the fiber (squares, eight orbits for each atom). (c) The ratio of the two values from 7 to 10 ms for both pairs, and their mean (gray).*

Every cloud of the study moves its atoms across the core on classical orbits. [`core/eit_3d.py`](../../core/eit_3d.py) replaces the orbits by the stationary states of the potential across the core. The light then acts on a wave function that covers a range of radii, and each photon changes the angular momentum about the axis. The equations are those of [Appendix E of chapter 36](../36_raman_cooling/APPENDIX.md#e-the-motion-in-three-dimensions), with the light of EIT cooling in place of the pulses. A step of 4 µs holds the motion between two photons, and halving the step finds the moment of each photon within 0.03 µs.

From 7 to 10 ms <!--v:wave_atoms-->300<!--/v--> atoms of the clock pair with one EOM on the D2 line end at ⟨n⟩ = <!--v:wave_d2_clock_eom-->0.0157 ± 0.0012<!--/v--> as wave functions and at <!--v:orbit_d2_clock_eom-->0.0144 ± 0.0005<!--/v--> on their orbits. For the stretched pair the two values are <!--v:wave_d2_stretched_eom-->0.0067 ± 0.0010<!--/v--> and <!--v:orbit_d2_stretched_eom-->0.0074 ± 0.0008<!--/v-->.

Together the wave functions of both pairs end at <!--v:wave_ratio-->1.05 ± 0.08<!--/v--> times the value of the orbits, and each pair lies within <!--v:wave_far-->0.9<!--/v--> standard errors of this mean. The clouds of the study therefore keep their classical orbits. The error of this ratio belongs to every ⟨n⟩ of the study beside the statistical one. [Chapter 39](../39_circular_lattice/VALIDATION.md#c-the-stretched-pair-in-two-other-programs) holds the same test in circular lattice light.

## Reproduction

```bash
cd chapters/14_polarization
python run.py      # results/*.json, below 0.6 GB per process, needs the results of chapters 11 to 13
python plots.py    # images/ and the generated tables and numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

Each part of a stage is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository. A stage runs alone by its name, and for one cloud as `python run.py pump:D1_tone`.
