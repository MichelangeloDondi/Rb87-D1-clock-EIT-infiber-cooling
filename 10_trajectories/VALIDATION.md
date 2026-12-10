# Chapter 10 validation

<!-- begin nav -->
[← 9. Radial motion](../09_radial_motion/README.md) · [10. Quantum trajectories](README.md) · [All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Atoms at rest](#atoms-at-rest) · [Radial energy](#radial-energy) · [Numerical parameters](#numerical-parameters) · [Reproduction](#reproduction)
<!-- end contents -->

The trajectories are tested in three ways: (i) atoms at rest against the master equation, which the trajectories unravel exactly, (ii) the radial energy against the recoil of the photons, and (iii) the numerical parameters, changed one at a time. [`checks.py`](checks.py) asserts each test.

## Atoms at rest

An atom at rest at a fixed radius obeys the master equation of chapter 8 at that radius, so that the mean of its trajectories must agree with that equation within the statistical error. Fig. V10.1 compares <!--v:count-->10000<!--/v--> trajectories of an atom on the axis and of one off the axis with the master equation, at the optimum of chapter 9. Along the whole curve they stay within <!--v:z_max-->2.3<!--/v--> standard errors of it. In 10 ms the trajectories lose a fraction <!--v:rest_lost0-->0<!--/v--> of the atom at r = <!--v:rest_r0-->0.0<!--/v--> µm and <!--v:rest_lost1-->2.0 × 10⁻⁴<!--/v--> of that at r = <!--v:rest_r1-->11.9<!--/v--> µm, against <!--v:rest_master0-->6.8 × 10⁻⁷<!--/v--> and <!--v:rest_master1-->2.7 × 10⁻⁴<!--/v--> in the master equation.

<!-- begin fixed -->
![Atoms at rest against the master equation](images/figV1_rest.png)

*__Fig. V10.1. Atoms at rest against the master equation.__ 10000 trajectories of an atom at rest on the axis and off it, p being the intensity of the guided mode relative to its value on the axis, against the master equation of chapter 8 at the same distance from the axis: (a) their mean over the master equation, with its standard error (band), and (b) their difference in standard errors, with the band of two standard errors (dotted).*
<!-- end fixed -->

## Radial energy

Between photons the radial energy, the kinetic energy plus V(r), changes only by the work of the axial term V′(r)⟨ψ|sin²(k_t z)|ψ⟩ of the force ([Model](README.md#model-and-parameters)), and a photon adds the kinetic energy of its kick, whose mean over the direction of the kick is E_R(1 − u²) ([Appendix B](APPENDIX.md)). Over the <!--v:trajectories-->99993<!--/v--> trajectories at the optimum, each up to its loss, the radial energy gained in 10 ms less the recoil energies of the photons and the work of the axial term is <!--v:balance-->(−0.200 ± 0.091) µK<!--/v-->, <!--v:balance_z-->2.2<!--/v--> standard errors from zero, while the recoil energies sum to <!--v:recoil_sum-->2.69<!--/v--> µK on average. In one step of <!--v:step-->1<!--/v--> µs an atom at the radial thermal speed moves <!--v:move-->0.14<!--/v--> µm, less than the <!--v:spacing-->0.16<!--/v--> µm between the radii of the generators.

## Numerical parameters

At the optimum, a cloud of <!--v:validation_count-->120012<!--/v--> trajectories of its own, drawn with other random numbers than those of the optimum, is run with the parameters of the chapter, the reference, and again with one numerical parameter changed, on the same atoms and seeds. Each trajectory draws the thresholds of its jumps, the channel of each jump, the azimuth of each transverse kick and its other random numbers from four generators of its own, so that a change that alters the number of draws of one kind, such as a shorter step, leaves the others in step. The two runs of each comparison then stay correlated, with a correlation of <!--v:corr_low-->0.23<!--/v--> to <!--v:corr_high-->0.64<!--/v--> between their means, and the paired difference is more precise than the difference of two independent runs. Every change leaves ⟨n⟩ after 10 ms within <!--v:significance-->2.5<!--/v--> standard errors of the paired difference, the largest at <!--v:worst-->0.2<!--/v--> (Fig. V10.2). The standard errors of the differences, <!--v:sem_low-->1.4<!--/v--> to <!--v:sem_high-->2.0<!--/v--> percent of ⟨n⟩, bound the effects that these tests resolve, and added in quadrature they give the numerical accuracy of about <!--v:num-->3<!--/v--> percent quoted for the cloud. Chapter 9 converges the same axial levels within two percent.

<!-- begin numerics -->
![Numerical parameters](images/figV2_numerics.png)

*__Fig. V10.2. Numerical parameters.__ The paired difference of ⟨n⟩ after 10 ms of the cloud of the validation with each change from the reference, on the same trajectories, in percent of the reference, with its standard error (bar) and 2.5 standard errors (dotted).*
<!-- end numerics -->

The reference run draws other random numbers than the trajectories at the optimum, so that it is an independent estimate of ⟨n⟩ after 10 ms there. It gives <!--v:reference-->(1.724 ± 0.029) × 10⁻²<!--/v-->, against <!--v:n10-->(1.817 ± 0.033) × 10⁻²<!--/v--> for the trajectories at the optimum ([Table 10.3](README.md#optimum-map-and-cooling-beyond-10-ms)), <!--v:ref_z-->2.1<!--/v--> standard errors apart.

## Reproduction

```bash
cd 10_trajectories
python run.py      # results/*.json, up to 0.8 GB per process, needs the results of chapter 9
python plots.py    # images/ and the generated tables and numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```
