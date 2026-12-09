# Chapter 9 validation

<!-- begin nav -->
[← 8. Frozen three-dimensional cloud](../../08_cloud/README.md) · [9. Radial motion](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [10. Quantum trajectories →](../../10_trajectories/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Numerical parameters](#numerical-parameters) · [The model](#the-model) · [Reproduction](#reproduction)
<!-- end contents -->

Each number of the chapter is compared with a refined computation. The table below is generated from [`results/`](../results/) by [`plots.py`](../plots.py), and [`checks.py`](../checks.py) asserts every comparison. Unless stated otherwise, the values refer to the optimum for the default initial temperature, for the whole cloud, where ⟨n⟩ after 10 ms is <!--v:n10-->2.92 × 10⁻²<!--/v-->.

## Numerical parameters

Each parameter of the computation is refined in turn: the number of distances from the axis at which the master equation of an atom at rest is solved, the number of its axial levels, the number of orbits and of starting phases, the time step of Eq. (1), and the numerical routes of chapter 8.

<!-- begin routes -->
| change | relative change of ⟨n⟩ after 10 ms | relative change of the stationary ⟨n⟩ |
|---|---|---|
| 28 instead of 19 distances from the axis | 1.2 × 10⁻² | 1.3 × 10⁻² |
| 38 instead of 32 axial levels at each distance | 4.0 × 10⁻³ | 3.6 × 10⁻³ |
| (12 + 6) × 6 instead of (8 + 4) × 4 orbits | 1.0 × 10⁻³ | 2.3 × 10⁻⁴ |
| 32 instead of 16 starting phases of each orbit | 7.1 × 10⁻⁶ | 2.7 × 10⁻⁵ |
| time step of 1.25 instead of 2.5 µs | 3.4 × 10⁻³ | 6.5 × 10⁻⁶ |
| emission pattern with 16 instead of 8 Gauss–Legendre nodes | 3.0 × 10⁻¹⁰ | 3.7 × 10⁻¹⁰ |
| Krylov space of 36 instead of 24 vectors | 1.8 × 10⁻³ | 4.9 × 10⁻⁵ |
<!-- end routes -->

*Table V9.1. The numerical parameters of the moving cloud at the optimum.*

The largest change is <!--v:worst-->1.3<!--/v--> percent. Each relaxation curve of an atom at rest, computed with <!--v:levels-->32<!--/v--> axial levels, changes by at most <!--v:krylov_curves-->4.3 × 10⁻³<!--/v--> from 50 µs on when six vectors are removed from its Krylov space; before 50 µs the coherent transient after the light is switched on is resolved less well, and Eq. (1) begins only after it. The fraction of atoms lost in 10 ms is <!--v:lost-->below 10⁻⁴<!--/v-->.

## The model

The tests of [`core/test_orbits.py`](../../core/test_orbits.py) check the parts of the model against limits that they must reproduce: the radial period of an orbit of small energy against the harmonic one, the time that the orbits of one energy spend at each distance against the uniform filling of the area that this energy reaches, the weights of the orbits against the thermal distribution of Eq. (A2), Eq. (1) integrated for an atom at rest against its relaxation curve, and the axial populations of the closure against the ⟨n⟩ they must give.

The incoherent treatment of the tones outside the coherent blocks requires every pair of them, other than the probe–control pair, to be far from a two-photon resonance (chapter 3, Appendix D). At the optimum, the smallest two-photon detuning among these pairs is <!--v:secular-->956<!--/v--> MHz, above the threshold of 5 MHz that the model enforces. The quasi-static description itself is tested in [chapter 10](../../10_trajectories/details/CHECK.md), against single atoms followed along their orbits with the explicit time-dependent dynamics.

The cut of the population is a choice of the model ([chapter 8](../../08_cloud/details/MODEL.md)), not a numerical parameter. Moved from <!--v:cut_r0-->20.0<!--/v--> µm to <!--v:cut_r-->24.4<!--/v--> µm, just inside the wall of the core, so that the population holds every bound atom whose orbit stays off the wall, it keeps <!--v:cut_kept-->57.4<!--/v--> instead of <!--v:cut_kept0-->51.7<!--/v--> percent of the thermal distribution in the core. At the settings of the optimum, ⟨n⟩ after 10 ms then <!--v:cut_effect-->rises by 10 percent<!--/v-->, and <!--v:cut_lost-->3.1<!--/v--> percent of the atoms are lost in 10 ms (`python run.py cut`).

## Reproduction

```bash
cd 09_radial_motion
python run.py      # results/*.json for the default initial temperature; below 0.5 GB per process; needs the results of chapter 8
python plots.py    # images/ and the generated tables and numbers of README.md and of the pages in details/
python checks.py   # one line PASS or FAIL per check
```
