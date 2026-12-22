# Chapter 9 validation

<!-- begin nav -->
[← 8. Frozen three-dimensional cloud](../08_cloud/README.md) · [9. Radial motion](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [10. Quantum trajectories →](../10_trajectories/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Numerical parameters](#numerical-parameters) · [The model](#the-model) · [Reproduction](#reproduction)
<!-- end contents -->

Each number of the chapter is compared with a refined computation. The figure below is drawn from [`results/`](results) by [`plots.py`](plots.py), and [`checks.py`](checks.py) asserts every comparison. Unless stated otherwise, the values refer to the optimum for the initial temperature of 200/30 µK and for the whole cloud. There ⟨n⟩ after 10 ms is <!--v:n10-->2.9 × 10⁻²<!--/v-->.

## Numerical parameters

Each parameter of the computation is refined in turn. The parameters are:

* the number of distances from the axis at which the master equation of an atom at rest is solved
* the number of its axial levels
* the number of orbits and of starting phases
* the time step of Eq. (1)
* the numerical routes of chapter 8.

<!-- begin routes -->
![Numerical parameters of the moving cloud](images/figV1_changes.png)

*__Fig. V9.1. Numerical parameters of the moving cloud.__ The relative change of ⟨n⟩ after 10 ms (filled) and of the stationary ⟨n⟩ (open) at the optimum when each numerical parameter is refined in turn, on a logarithmic scale.*
<!-- end routes -->

The largest change is <!--v:worst-->1.3<!--/v--> percent. Each relaxation curve of an atom at rest is computed with <!--v:levels-->32<!--/v--> axial levels. It is marched in spans, each with a Krylov space of its own ([Appendix A](APPENDIX.md#a-the-quasi-static-equation)). In each span six fewer vectors change its populations by at most <!--v:krylov_curves-->1.0 × 10⁻⁵<!--/v--> of the trace. Along each curve the fraction lost never falls by more than 10⁻³ of itself and 10⁻⁵, the tolerance of the populations. Eq. (1) begins after the coherent transient of the first tens of microseconds. The fraction of atoms lost in 10 ms is <!--v:lost-->2.9 × 10⁻⁴<!--/v-->.

## The model

The tests of [`core/test_orbits.py`](../../core/test_orbits.py) check the parts of the model against limits that they must reproduce.

1. The radial period of an orbit of small energy is the harmonic one. The time that the orbits of one energy spend at each distance fills uniformly the area that this energy reaches. The weights of the orbits give the thermal distribution of Eq. (A2).
2. Eq. (1) integrated for an atom at rest gives its relaxation curve, with loss rates that are never negative. The axial populations of the closure give the ⟨n⟩ that they must.
3. The march of a closed system loses no atom, to 10⁻¹¹ over 100 ms. That of a small system with a leak gives the exact exponential of its generator.

The incoherent treatment of the tones outside the coherent blocks requires every other pair of tones to be far from a two-photon resonance (Appendix D of chapter 3). At the optimum the smallest two-photon detuning among these pairs is <!--v:secular-->956<!--/v--> MHz. The quasi-static description itself is tested in [chapter 10](../10_trajectories/README.md#validation-of-the-quasi-static-approximation), against single atoms followed along their orbits with the explicit time-dependent dynamics.

The cut of the population is a choice of the model ([chapter 8](../08_cloud/README.md#model-and-parameters)) and not a numerical parameter. It is moved from <!--v:cut_r0-->20.0<!--/v--> µm to <!--v:cut_r-->24.4<!--/v--> µm. The population then holds every bound atom whose orbit stays off the wall. It keeps <!--v:cut_kept-->57.4<!--/v--> instead of <!--v:cut_kept0-->51.7<!--/v--> percent of the thermal distribution in the core. At the settings of the optimum ⟨n⟩ after 10 ms then <!--v:cut_effect-->rises by 10 percent<!--/v-->. Also <!--v:cut_lost-->3.1<!--/v--> percent of the atoms are lost in 10 ms (`python run.py cut`).

## Reproduction

```bash
cd chapters/09_radial_motion
python run.py      # results/*.json for the initial temperature of 200/30 µK, about 1 GB per process, needs the results of chapter 8
python plots.py    # images/ and the generated tables and numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

The convergence of the radial force in its numerical parameters takes several minutes, so `run_checks.py` skips it. It runs from the root of the repository with `python core/slow_test_force.py`.
