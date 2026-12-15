# Chapter 9 validation

<!-- begin nav -->
[← 8. Frozen three-dimensional cloud](../08_cloud/README.md) · [9. Radial motion](README.md) · [All chapters](../README.md#cooling-models-and-numerical-results) · [Index](../INDEX.md) · [10. Quantum trajectories →](../10_trajectories/README.md)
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

The largest change is <!--v:worst-->1.3<!--/v--> percent. Each relaxation curve of an atom at rest is computed with <!--v:levels-->32<!--/v--> axial levels. It changes by at most <!--v:krylov_curves-->4.3 × 10⁻³<!--/v--> from 50 µs on when six vectors are removed from its Krylov space. Before 50 µs the coherent transient after the light is switched on is resolved less well, and Eq. (1) begins only after it. The computed fraction of atoms lost in 10 ms is negative, and its magnitude is <!--v:lost-->below 10⁻⁴<!--/v-->. A negative loss is unphysical, so the numerical error of this loss is at least its magnitude ([Known limitations](../docs/LIMITATIONS.md#cloud-selection-in-chapters-810)).

## The model

The tests of [`core/test_orbits.py`](../core/test_orbits.py) check the parts of the model against limits that they must reproduce.

| part of the model | limit that it must reproduce |
|---|---|
| the radial period of an orbit of small energy | the harmonic period |
| the time that the orbits of one energy spend at each distance | the uniform filling of the area that this energy reaches |
| the weights of the orbits | the thermal distribution of Eq. (A2) |
| Eq. (1) integrated for an atom at rest | its relaxation curve |
| the axial populations of the closure | the ⟨n⟩ they must give |

The incoherent treatment of the tones outside the coherent blocks requires every other pair of tones to be far from a two-photon resonance (Appendix D of chapter 3). The probe–control pair is the exception. At the optimum the smallest two-photon detuning among these pairs is <!--v:secular-->956<!--/v--> MHz. This lies above the threshold of 5 MHz that the model enforces. The quasi-static description itself is tested in [chapter 10](../10_trajectories/README.md#validation-of-the-quasi-static-approximation), against single atoms followed along their orbits with the explicit time-dependent dynamics.

The cut of the population is a choice of the model ([chapter 8](../08_cloud/README.md#model-and-parameters)) and not a numerical parameter. Consider the cut moved from <!--v:cut_r0-->20.0<!--/v--> µm to <!--v:cut_r-->24.4<!--/v--> µm. The new cut lies just inside the wall of the core, so that the population holds every bound atom whose orbit stays off the wall. It keeps <!--v:cut_kept-->57.4<!--/v--> instead of <!--v:cut_kept0-->51.7<!--/v--> percent of the thermal distribution in the core. At the settings of the optimum ⟨n⟩ after 10 ms then <!--v:cut_effect-->rises by 10 percent<!--/v-->. Also <!--v:cut_lost-->3.1<!--/v--> percent of the atoms are lost in 10 ms (`python run.py cut`).

## Reproduction

```bash
cd 09_radial_motion
python run.py      # results/*.json for the initial temperature of 200/30 µK, below 0.5 GB per process, needs the results of chapter 8
python plots.py    # images/ and the generated tables and numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```
