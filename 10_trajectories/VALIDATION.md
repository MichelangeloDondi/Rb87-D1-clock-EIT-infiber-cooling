# Chapter 10 validation

The trajectories are tested in three ways: atoms at rest against the master equation, which the trajectories unravel exactly; the radial energy against the recoil of the photons; and the numerical parameters, changed one at a time. [`checks.py`](checks.py) asserts each test.

## Atoms at rest

An atom at rest at a fixed radius obeys the master equation of chapter 8 at that radius, so that the mean of its trajectories must agree with that equation within the statistical error. Table V10.1 compares <!--v:count-->10000<!--/v--> trajectories of an atom on the axis and of one off the axis with the master equation, at the optimum of chapter 9; along the whole curve they stay within <!--v:z_max-->2.1<!--/v--> standard errors of it.

<!-- begin fixed -->
| atom at rest | ⟨n⟩ after 0.1 ms | after 1 ms | after 10 ms | fraction lost in 10 ms | largest deviation |
|---|---|---|---|---|---|
| r = 0.0 µm, p = 1.000 | 1.454 ± 0.020 / 1.46 × 10⁰ | (4.084 ± 0.088) × 10⁻¹ / 4.01 × 10⁻¹ | (2.420 ± 0.090) × 10⁻² / 2.55 × 10⁻² | 0 / 3.7 × 10⁻⁵ | 1.9 at 8.25 ms |
| r = 11.9 µm, p = 0.517 | 2.429 ± 0.029 / 2.48 × 10⁰ | 1.825 ± 0.023 / 1.86 × 10⁰ | (1.650 ± 0.042) × 10⁻¹ / 1.66 × 10⁻¹ | 1.4 × 10⁻³ / 1.7 × 10⁻³ | 2.1 at 0.01 ms |
<!-- end fixed -->

*Table V10.1. ⟨n⟩ of the trajectories of an atom at rest, with its standard error, against the master equation of chapter 8 (trajectories / master equation); the fraction lost in 10 ms; and the largest deviation along the curve, in standard errors, with its time. p is the intensity of the guided mode relative to its value on the axis.*

## Radial energy

Between photons the radial motion conserves its energy, and a photon adds the kinetic energy of its kick, whose mean over the direction of the kick is E_R(1 − u²) (Appendix B). Over the <!--v:trajectories-->100048<!--/v--> trajectories at the optimum, each up to its loss, the radial energy gained in 10 ms less the recoil energies of the photons is <!--v:balance-->(−0.019 ± 0.081) µK<!--/v-->, <!--v:balance_z-->0.2<!--/v--> standard errors from zero, while the recoil energies sum to <!--v:recoil_sum-->2.19<!--/v--> µK on average. In one step of <!--v:step-->1<!--/v--> µs an atom at the radial thermal speed moves <!--v:move-->0.14<!--/v--> µm, less than the <!--v:spacing-->0.16<!--/v--> µm between the radii of the generators.

## Numerical parameters

At the optimum, a stratified subset of <!--v:validation_count-->30000<!--/v--> trajectories, the first ones of each atom, is run again with one numerical parameter changed and the same random numbers. Every change leaves ⟨n⟩ after 10 ms within <!--v:significance-->2.5<!--/v--> standard errors of the paired difference, the largest at <!--v:worst-->1.2<!--/v--> (Table V10.2). The standard errors of the differences, <!--v:sem_low-->3.8<!--/v--> to <!--v:sem_high-->4.3<!--/v--> percent of ⟨n⟩, bound the effects that these tests resolve; chapter 9 converges the same axial levels within two percent.

<!-- begin numerics -->
| change | ⟨n⟩ after 10 ms | difference from the reference | in standard errors |
|---|---|---|---|
| none, the reference | (1.540 ± 0.058) × 10⁻² | | |
| 256 instead of 128 radii of the local generators | (1.466 ± 0.056) × 10⁻² | (−7.1 ± 6.6) × 10⁻⁴ | 1.1 |
| time step of 0.5 instead of 1 µs | (1.469 ± 0.057) × 10⁻² | (−7.4 ± 6.1) × 10⁻⁴ | 1.2 |
| 26 instead of 20 axial levels of each site, from the same starting levels | (1.510 ± 0.062) × 10⁻² | (−3.3 ± 5.9) × 10⁻⁴ | 0.6 |
<!-- end numerics -->

*Table V10.2. ⟨n⟩ after 10 ms of the subset at the optimum with each change, and its paired difference from the reference, with their standard errors.*

The reference run repeats these trajectories with the random numbers of the optimum and gives <!--v:reference-->(1.540 ± 0.058) × 10⁻²<!--/v-->, against <!--v:n10-->(1.454 ± 0.029) × 10⁻²<!--/v--> for all the trajectories at the optimum (Table 10.1).
