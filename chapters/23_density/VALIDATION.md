# Chapter 23 validation

<!-- begin nav -->
[← 22. The trapping wavelength](../22_trapping_wavelength/README.md) · [23. The atomic density](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [24. Tolerances and tuning →](../24_tolerances/README.md)
<!-- end nav -->

## The collisions

The mean rate at which the atoms of the trajectories collide agrees with Eq. (23.2) within <!--v:rate_check-->5<!--/v--> percent. The axial energy that they gain agrees with the average over Eq. (A1) within <!--v:heat_check-->4<!--/v--> percent. With no partner the clouds are those of a site with one atom.

The response to one collision (Fig. 23.2b) follows <!--v:response_count-->3,300<!--/v--> atoms from the axial ground level, with and without a round of collisions at the start. Eq. (23.3) with this response and the slopes of Fig. 23.2a agree within <!--v:slope_check-->26<!--/v--> percent.

⟨n⟩ rises nearly in proportion to the partners. In the light for one atom, <!--v:few_clouds-->20<!--/v--> clouds of the clock pair with one EOM on the D2 line reach <!--v:few_n-->0.0345 ± 0.0013<!--/v--> with <!--v:partners_1e4-->1.4<!--/v--> partners, and <!--v:many_clouds-->12<!--/v--> clouds at <!--v:many_n-->0.148 ± 0.004<!--/v--> with <!--v:partners_1e5-->14<!--/v-->. Without partners the pair reaches <!--v:few_none-->0.0173 ± 0.0004<!--/v--> in sites that keep the same 24 axial levels ([chapter 14](../14_polarization/VALIDATION.md#f-the-axial-levels)). The straight line between the last two values gives <!--v:few_line-->0.0304 ± 0.0005<!--/v--> at <!--v:partners_1e4-->1.4<!--/v--> partners. The clouds lie <!--v:few_over-->13<!--/v--> percent above it, <!--v:few_sigma-->2.8<!--/v--> standard errors. The cause of this curvature is not known.

The clouds follow <!--v:count-->2,200<!--/v--> atoms with <!--v:levels-->24<!--/v--> axial levels. An atom that a collision lifts above these levels counts as lost, although the site binds more of them. The other losses are evaporation, since a collision can also give an atom more radial energy than the depth of the trap. With 20 partners <!--v:lost_20-->16 to 19<!--/v--> percent of the atoms are lost in 10 ms.

## The probe

![The mean axial occupation of four clouds at the full and at half the power of the probe, against the time scaled with the power](images/figV1_half.png)

*__Fig. V23.1. Half the power of the probe.__ ⟨n⟩ of the four clouds at the full power (lines) and at half of it (symbols), against the time multiplied by the relative power.*

Eq. (23.4) takes the cooling and the scattering to be proportional to the power of the probe. The clouds were followed again with half of it. Their ⟨n⟩ then takes <!--v:slow_low-->1.5<!--/v--> to <!--v:slow_high-->1.6<!--/v--> times as long to fall to 0.5, less than the assumed factor of two (Fig. V23.1). The delays of the chapter are therefore upper bounds. An atom scatters up to <!--v:more-->48<!--/v--> percent more than half of the photons in the first 0.3 ms, so that a probe that has lost half of its power loses the rest somewhat faster than in Fig. 23.3b.

The photons of Fig. 23.3a are all those that an atom scatters, from every tone. The probe supplies only a part of them.

## Omitted effects

The partners stay at their temperature, while every atom of the cloud cools. The axial density is that of the ground level throughout, although a hot atom meets a lower one. The rates are thus too high in the first milliseconds. The partners also keep the velocities that would leave the trap, which adds about a fifth to the heat ([chapter 37](../37_best_scheme/VALIDATION.md#c-the-collisions)). In Fig. 23.5b the atoms follow their partners after about 10 ms, the time between two collisions.

The cooling light can also excite two close atoms together. Light above the transition couples them to a repulsive molecular state, from which they can leave the trap. An estimate after Landau and Zener leaves out the dark state. The probe on its transition then excites <!--v:assisted_d2_tone-->2<!--/v--> percent of the atoms per partner in 10 ms, compared with <!--v:elastic-->10<!--/v--> percent that collide elastically. Two atoms in the dark state do not absorb this light even when they are close, since it couples to each of them alone.

The dark state does not protect from the F = 1 repumper and from the probe on the other excited levels. They excite <!--v:rest_d2_tone-->1.5<!--/v--> percent of the atoms per partner in 10 ms in the design of [chapter 13](../13_second_drive/README.md). In the stretched pair on the D2 line it is <!--v:rest_d2_stretched-->0.05<!--/v--> percent, since σ⁺ light from |1,+1⟩ reaches a single sublevel. Both shares grow as the inverse of the radial temperature. The decay of the number of atoms with the light on and off measures them.

## Reproduction

```bash
cd chapters/23_density
python run.py      # results/*.json, below 0.8 GB per process, needs the results of chapters 10, 13 and 17
python plots.py    # images/ and the generated numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

Each cloud is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository. A stage runs alone by its name, and for one cloud as `python run.py clouds:D2_tone`.
