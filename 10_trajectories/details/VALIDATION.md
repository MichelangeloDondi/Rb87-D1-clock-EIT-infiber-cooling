# Chapter 10 validation

<!-- begin nav -->
[← 9. Radial motion](../../09_radial_motion/README.md) · [10. Quantum trajectories](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Atoms at rest](#atoms-at-rest) · [Radial energy](#radial-energy) · [Numerical parameters](#numerical-parameters) · [Reproduction](#reproduction)
<!-- end contents -->

The trajectories are tested in three ways: (i) atoms at rest against the master equation, which the trajectories unravel exactly, (ii) the radial energy against the recoil of the photons, and (iii) the numerical parameters, changed one at a time. [`checks.py`](../checks.py) asserts each test.

## Atoms at rest

An atom at rest at a fixed radius obeys the master equation of chapter 8 at that radius, so that the mean of its trajectories must agree with that equation within the statistical error. Table V10.1 compares <!--v:count-->10000<!--/v--> trajectories of an atom on the axis and of one off the axis with the master equation, at the optimum of chapter 9. Along the whole curve they stay within <!--v:z_max-->2.3<!--/v--> standard errors of it.

<!-- begin fixed -->
| atom at rest | ⟨n⟩ after 0.1 ms | after 1 ms | after 10 ms | fraction lost in 10 ms | largest deviation |
|---|---|---|---|---|---|
| r = 0.0 µm, p = 1.000 | 1.455 ± 0.019 / 1.46 | (4.153 ± 0.080) × 10⁻¹ / 4.05 × 10⁻¹ | (3.97 ± 0.12) × 10⁻² / 3.91 × 10⁻² | 0 / 6.8 × 10⁻⁷ | 2.0 at 8.25 ms |
| r = 11.9 µm, p = 0.517 | 2.403 ± 0.030 / 2.46 | 1.436 ± 0.022 / 1.47 | (6.90 ± 0.22) × 10⁻² / 6.86 × 10⁻² | 2.0 × 10⁻⁴ / 2.7 × 10⁻⁴ | 2.3 at 0.01 ms |
<!-- end fixed -->

*Table V10.1. ⟨n⟩ of the trajectories of an atom at rest, with its standard error, against the master equation of chapter 8 (trajectories / master equation), the fraction lost in 10 ms, and the largest deviation along the curve in standard errors, with its time. p is the intensity of the guided mode relative to its value on the axis.*

## Radial energy

Between photons the radial energy, the kinetic energy plus V(r), changes only by the work of the axial term V′(r)⟨ψ|sin²(k_t z)|ψ⟩ of the force ([Model](MODEL.md)), and a photon adds the kinetic energy of its kick, whose mean over the direction of the kick is E_R(1 − u²) ([Appendix B](APPENDIX.md)). Over the <!--v:trajectories-->99993<!--/v--> trajectories at the optimum, each up to its loss, the radial energy gained in 10 ms less the recoil energies of the photons and the work of the axial term is <!--v:balance-->(−0.200 ± 0.091) µK<!--/v-->, <!--v:balance_z-->2.2<!--/v--> standard errors from zero, while the recoil energies sum to <!--v:recoil_sum-->2.69<!--/v--> µK on average. In one step of <!--v:step-->1<!--/v--> µs an atom at the radial thermal speed moves <!--v:move-->0.14<!--/v--> µm, less than the <!--v:spacing-->0.16<!--/v--> µm between the radii of the generators.

## Numerical parameters

At the optimum, a stratified subset of <!--v:validation_count-->30044<!--/v--> trajectories, the first ones of each atom, is run again with one numerical parameter changed and the same random numbers. Every change leaves ⟨n⟩ after 10 ms within <!--v:significance-->2.5<!--/v--> standard errors of the paired difference, the largest at <!--v:worst-->1.5<!--/v--> (Table V10.2). The standard errors of the differences, <!--v:sem_low-->3.8<!--/v--> to <!--v:sem_high-->4.3<!--/v--> percent of ⟨n⟩, bound the effects that these tests resolve. Chapter 9 converges the same axial levels within two percent.

<!-- begin numerics -->
| change | ⟨n⟩ after 10 ms | difference from the reference | in standard errors |
|---|---|---|---|
| none, the reference | (1.817 ± 0.056) × 10⁻² | | |
| 256 instead of 128 radii of the local generators | (1.809 ± 0.062) × 10⁻² | (−2.1 ± 7.8) × 10⁻⁴ | 0.3 |
| time step of 0.5 instead of 1 µs | (1.731 ± 0.057) × 10⁻² | (−8.1 ± 7.0) × 10⁻⁴ | 1.2 |
| 38 instead of 32 axial levels of each site, the start included | (1.691 ± 0.056) × 10⁻² | (−1.11 ± 0.73) × 10⁻³ | 1.5 |
<!-- end numerics -->

*Table V10.2. ⟨n⟩ after 10 ms of the subset at the optimum with each change, and its paired difference from the reference, with their standard errors.*

The reference run repeats these trajectories with the random numbers of the optimum and gives <!--v:reference-->(1.817 ± 0.056) × 10⁻²<!--/v-->, against <!--v:n10-->(1.817 ± 0.033) × 10⁻²<!--/v--> for all the trajectories at the optimum ([Table 10.4](OPTIMUM.md)).

## Reproduction

```bash
cd 10_trajectories
python run.py      # results/*.json, up to 0.8 GB per process, needs the results of chapter 9
python plots.py    # images/ and the generated tables and numbers of README.md and of the pages in details/
python checks.py   # one line PASS or FAIL per check
```
