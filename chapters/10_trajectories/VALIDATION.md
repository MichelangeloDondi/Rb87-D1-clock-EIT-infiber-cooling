# Chapter 10 validation

<!-- begin nav -->
[← 9. Radial motion](../09_radial_motion/README.md) · [10. Quantum trajectories](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [11. The D2 line →](../11_d2_line/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Atoms at rest](#atoms-at-rest) · [Radial energy](#radial-energy) · [Numerical parameters](#numerical-parameters) · [Losses and the highest levels](#losses-and-the-highest-levels) · [Reproduction](#reproduction)
<!-- end contents -->

The trajectories are tested in three ways. The first test compares atoms at rest with the master equation, which the trajectories unravel exactly. The second compares the radial energy with the recoil of the photons. The third changes the numerical parameters one at a time. [`checks.py`](checks.py) asserts each test.

## Atoms at rest

An atom at rest at a fixed radius obeys the master equation of chapter 8 at that radius. The mean of its trajectories must therefore agree with that equation within the statistical error. Fig. V10.1 compares <!--v:count-->10000<!--/v--> trajectories of an atom on the axis and of one off the axis with the master equation, at the optimum of chapter 9. Along the whole curve they stay within <!--v:z_max-->1.9<!--/v--> standard errors of it. In 10 ms the trajectories lose a fraction <!--v:rest_lost0-->0<!--/v--> of the atom at r = <!--v:rest_r0-->0.0<!--/v--> µm and <!--v:rest_lost1-->2.0 × 10⁻⁴<!--/v--> of that at r = <!--v:rest_r1-->11.9<!--/v--> µm. The master equation gives <!--v:rest_master0-->8.3 × 10⁻⁷<!--/v--> and <!--v:rest_master1-->2.7 × 10⁻⁴<!--/v-->.

<!-- begin fixed -->
![Atoms at rest against the master equation](images/figV1_rest.png)

*__Fig. V10.1. Atoms at rest against the master equation.__ 10000 trajectories of an atom at rest on the axis and off it, against the master equation of chapter 8 at the same distance from the axis. Here p is the intensity of the guided mode relative to its value on the axis. (a) Their mean over the master equation with its standard error (band). (b) Their difference in standard errors, with the band of two standard errors (dotted).*
<!-- end fixed -->

## Radial energy

The radial energy is the kinetic energy plus V(r). Between photons it changes only by the work of the axial term V′(r)⟨ψ|sin²(k_t z)|ψ⟩ of the force ([Model](README.md#model-and-parameters)). A photon adds the kinetic energy of its kick, whose mean over the direction of the kick is E_R(1 − u²) ([Appendix B](APPENDIX.md)). Consider the radial energy gained in 10 ms less the recoil energies of the photons and the work of the axial term. Its mean over the <!--v:trajectories-->99993<!--/v--> trajectories at the optimum is <!--v:balance-->(0.057 ± 0.092) µK<!--/v-->. Each trajectory is followed up to its loss. This mean is <!--v:balance_z-->0.6<!--/v--> standard errors from zero. The recoil energies sum to <!--v:recoil_sum-->2.69<!--/v--> µK on average. In one step of <!--v:step-->1<!--/v--> µs an atom at the radial thermal speed moves <!--v:move-->0.14<!--/v--> µm, less than the <!--v:spacing-->0.16<!--/v--> µm between the radii of the generators.

## Numerical parameters

At the optimum a cloud of <!--v:validation_count-->120012<!--/v--> trajectories of its own is run. Its jumps draw other random numbers than those of the optimum. The run with the parameters of the chapter is the reference. The cloud is run again with one numerical parameter changed on the same atoms and seeds. The random numbers of each trajectory come from four generators of its own ([Appendix D](APPENDIX.md#d-statistics)). The correlation between the means of the two runs of each comparison is then <!--v:corr_low-->0.24<!--/v--> to <!--v:corr_high-->0.74<!--/v-->. Fig. V10.2 compares each run with the reference in two ways. The first is the difference of the two means, each over the atoms still trapped in its own run. The second is the mean difference over the trajectories trapped in both runs, with the paired standard error.

<!-- begin numerics -->
![Numerical parameters](images/figV2_numerics.png)

*__Fig. V10.2. Numerical parameters.__ The change of ⟨n⟩ after 10 ms with each numerical parameter, from the reference. Each change is given twice. The first is the difference of the two means, each over the atoms still trapped in its own run. The second is the mean difference over the trajectories trapped in both runs. Each is in percent of the reference, with its standard error (bar) and 2.5 standard errors (dotted). Both standard errors are paired.*
<!-- end numerics -->

Every change moves ⟨n⟩ after 10 ms by at most <!--v:change_max-->1.7<!--/v--> percent. This is at most <!--v:worst-->1.4<!--/v--> standard errors of either difference. The paired standard errors are <!--v:sem_low-->1.2<!--/v--> to <!--v:sem_high-->2.1<!--/v--> percent of ⟨n⟩. The tests thus find no numerical error of the cloud. A change smaller than about twice these errors would escape them. They therefore do not bound the numerical error below a few percent. Chapter 9 converges the same axial levels within two percent.

The reference run is a second estimate of ⟨n⟩ after 10 ms at the optimum. It gives <!--v:reference-->(1.761 ± 0.030) × 10⁻²<!--/v-->. For the trajectories at the optimum the value is <!--v:n10-->(1.751 ± 0.036) × 10⁻²<!--/v--> ([Table 10.1](README.md#optimum-map-and-cooling-beyond-10-ms)). The two differ by <!--v:ref_z-->0.2<!--/v--> times their standard errors added in quadrature. The two runs are only partly independent, so that this ratio overstates their agreement. Their jumps draw other random numbers. The first trajectories of each atom start in the same axial levels in both runs ([Appendix D](APPENDIX.md#d-statistics)).

## Losses and the highest levels

A site on the axis binds <!--v:loss_bound-->48<!--/v--> axial levels. The model keeps the <!--v:loss_kept-->46<!--/v--> that converge in its basis of <!--v:loss_basis0-->240<!--/v--> oscillator states, and an atom above them counts as lost. A second cloud has a basis of <!--v:loss_basis-->480<!--/v--> states, which holds every bound level. It has the same atoms and the same random numbers. A third one follows the atoms without the cooling light.

![Atoms lost within 10 ms with the cooling light and without it, by the way in which they are lost](images/figV3_losses.png)

*__Fig. V10.3. Losses.__ Simulated share of the atoms that is lost within 10 ms with the cooling light and without it, with its statistical error. An atom is lost in a site that no longer binds its axial level, on the wall of the core or through a recoil above the bound levels.*

Of the <!--v:loss_atoms-->10,137<!--/v--> trajectories of this chapter <!--v:loss_all-->1.9<!--/v--> percent are lost within 10 ms (Fig. V10.3). The atoms that enter a site which no longer binds their level are <!--v:loss_spill-->1.2<!--/v--> percent, those that reach the wall <!--v:loss_wall-->0.7<!--/v--> and those that a recoil lifts above the bound levels <!--v:loss_recoil-->0.1<!--/v-->.

With every bound level ⟨n⟩ changes by <!--v:loss_change-->(+0.04 ± 0.08) × 10⁻²<!--/v--> and the atoms lost by <!--v:loss_moved-->0.00<!--/v--> percentage points. Without the light <!--v:loss_dark-->1.1<!--/v--> percent of the atoms are lost in the same time. These are hot atoms that move outward, where the site is shallower and no longer binds their axial level. The light therefore adds about <!--v:loss_light-->0.8<!--/v--> percentage points.

## Reproduction

```bash
cd chapters/10_trajectories
python run.py      # results/*.json, up to 1.1 GB per process, needs the results of chapter 9
python plots.py    # images/ and the generated tables and numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

The convergence of the radial force in its numerical parameters takes several minutes, so `run_checks.py` skips it. It runs from the root of the repository with `python core/slow_test_force.py`.
