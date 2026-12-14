# Chapter 10 validation

<!-- begin nav -->
[← 9. Radial motion](../09_radial_motion/README.md) · [10. Quantum trajectories](README.md) · [All chapters](../README.md#cooling-models-and-numerical-results) · [Index](../INDEX.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Atoms at rest](#atoms-at-rest) · [Radial energy](#radial-energy) · [Numerical parameters](#numerical-parameters) · [Reproduction](#reproduction)
<!-- end contents -->

The trajectories are tested in three ways. The first test compares atoms at rest with the master equation, which the trajectories unravel exactly. The second compares the radial energy with the recoil of the photons. The third changes the numerical parameters one at a time. [`checks.py`](checks.py) asserts each test.

## Atoms at rest

An atom at rest at a fixed radius obeys the master equation of chapter 8 at that radius. The mean of its trajectories must therefore agree with that equation within the statistical error. Fig. V10.1 compares <!--v:count-->10000<!--/v--> trajectories of an atom on the axis and of one off the axis with the master equation, at the optimum of chapter 9. Along the whole curve they stay within <!--v:z_max-->2.3<!--/v--> standard errors of it. In 10 ms the trajectories lose a fraction <!--v:rest_lost0-->0<!--/v--> of the atom at r = <!--v:rest_r0-->0.0<!--/v--> µm and <!--v:rest_lost1-->2.0 × 10⁻⁴<!--/v--> of that at r = <!--v:rest_r1-->11.9<!--/v--> µm. The master equation gives <!--v:rest_master0-->6.8 × 10⁻⁷<!--/v--> and <!--v:rest_master1-->2.7 × 10⁻⁴<!--/v-->.

<!-- begin fixed -->
![Atoms at rest against the master equation](images/figV1_rest.png)

*__Fig. V10.1. Atoms at rest against the master equation.__ 10000 trajectories of an atom at rest on the axis and off it, against the master equation of chapter 8 at the same distance from the axis. Here p is the intensity of the guided mode relative to its value on the axis. (a) Their mean over the master equation with its standard error (band). (b) Their difference in standard errors, with the band of two standard errors (dotted).*
<!-- end fixed -->

## Radial energy

The radial energy is the kinetic energy plus V(r). Between photons it changes only by the work of the axial term V′(r)⟨ψ|sin²(k_t z)|ψ⟩ of the force ([Model](README.md#model-and-parameters)). A photon adds the kinetic energy of its kick, whose mean over the direction of the kick is E_R(1 − u²) ([Appendix B](APPENDIX.md)). Consider the radial energy gained in 10 ms less the recoil energies of the photons and the work of the axial term. Its mean over the <!--v:trajectories-->99993<!--/v--> trajectories at the optimum is <!--v:balance-->(−0.200 ± 0.091) µK<!--/v-->. Each trajectory is followed up to its loss. This mean is <!--v:balance_z-->2.2<!--/v--> standard errors from zero. The recoil energies sum to <!--v:recoil_sum-->2.69<!--/v--> µK on average. In one step of <!--v:step-->1<!--/v--> µs an atom at the radial thermal speed moves <!--v:move-->0.14<!--/v--> µm, less than the <!--v:spacing-->0.16<!--/v--> µm between the radii of the generators.

## Numerical parameters

At the optimum a cloud of <!--v:validation_count-->120012<!--/v--> trajectories of its own is run. These trajectories are drawn with other random numbers than those of the optimum. The run with the parameters of the chapter is the reference. The cloud is run again with one numerical parameter changed on the same atoms and seeds. The random numbers of each trajectory come from four generators of its own ([Appendix D](APPENDIX.md#d-statistics)). The two runs of each comparison then stay correlated. The correlation between their means is <!--v:corr_low-->0.23<!--/v--> to <!--v:corr_high-->0.64<!--/v-->. The paired difference is therefore more precise than the difference of two independent runs. Every change leaves ⟨n⟩ after 10 ms within <!--v:significance-->2.5<!--/v--> standard errors of the paired difference, the largest at <!--v:worst-->0.2<!--/v--> standard errors (Fig. V10.2). The standard errors of the differences are <!--v:sem_low-->1.4<!--/v--> to <!--v:sem_high-->2.0<!--/v--> percent of ⟨n⟩. They bound the effects that these tests resolve. Added in quadrature they give the numerical accuracy of about <!--v:num-->3<!--/v--> percent quoted for the cloud. Chapter 9 converges the same axial levels within two percent.

<!-- begin numerics -->
![Numerical parameters](images/figV2_numerics.png)

*__Fig. V10.2. Numerical parameters.__ The paired difference of ⟨n⟩ after 10 ms with each change from the reference, for the cloud of the validation on the same trajectories. It is in percent of the reference, with its standard error (bar) and 2.5 standard errors (dotted).*
<!-- end numerics -->

The reference run draws other random numbers than the trajectories at the optimum. It is therefore an independent estimate of ⟨n⟩ after 10 ms there. It gives <!--v:reference-->(1.724 ± 0.029) × 10⁻²<!--/v-->. For the trajectories at the optimum the value is <!--v:n10-->(1.817 ± 0.033) × 10⁻²<!--/v--> ([Table 10.3](README.md#optimum-map-and-cooling-beyond-10-ms)). The two are <!--v:ref_z-->2.1<!--/v--> standard errors apart.

## Reproduction

```bash
cd 10_trajectories
python run.py      # results/*.json, up to 0.8 GB per process, needs the results of chapter 9
python plots.py    # images/ and the generated tables and numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```
