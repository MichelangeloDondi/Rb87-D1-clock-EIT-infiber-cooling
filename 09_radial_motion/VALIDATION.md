# Chapter 9 validation

Each number of the chapter is compared with a refined computation. The table below is generated from [`results/`](results/) by [`plots.py`](plots.py), and [`checks.py`](checks.py) asserts every comparison. Unless stated otherwise, the values refer to the optimum of the default start, for the whole cloud, where ⟨n⟩ after 10 ms is <!--v:n10-->2.12 × 10⁻²<!--/v-->.

## Numerical parameters

Each parameter of the computation is refined in turn: the number of distances from the axis at which the master equation of an atom at rest is solved, the number of its axial levels, the number of orbits and of starting phases, the time step of Eq. (1), and the numerical routes of chapter 8.

<!-- begin routes -->
| change | relative change of ⟨n⟩ after 10 ms | relative change of the stationary ⟨n⟩ |
|---|---|---|
| 24 instead of 16 distances from the axis | 1.3 × 10⁻² | 1.6 × 10⁻² |
| 26 instead of 20 axial levels at each distance | 2.0 × 10⁻² | 1.4 × 10⁻² |
| 12 × 6 instead of 8 × 4 orbits | 5.0 × 10⁻³ | 1.3 × 10⁻³ |
| 32 instead of 16 starting phases of each orbit | 4.3 × 10⁻⁵ | 7.5 × 10⁻⁷ |
| time step of 1.25 instead of 2.5 µs | 1.9 × 10⁻³ | 1.4 × 10⁻⁵ |
| emission pattern with 16 instead of 8 Gauss–Legendre nodes | 2.4 × 10⁻¹⁰ | 3.1 × 10⁻¹⁰ |
| Krylov space of 36 instead of 24 vectors | 1.3 × 10⁻³ | 5.5 × 10⁻⁶ |
<!-- end routes -->

*Table V9.1. The numerical parameters of the moving cloud at the optimum.*

The largest change is <!--v:worst-->2.0<!--/v--> percent. Each relaxation curve of an atom at rest, computed with <!--v:levels-->20<!--/v--> axial levels, changes by at most <!--v:krylov_curves-->7.1 × 10⁻³<!--/v--> from 50 µs on when six vectors are removed from its Krylov space; before 50 µs the coherent transient after the light is switched on is resolved less well, and Eq. (1) begins only after it. The fraction of atoms lost in 10 ms is <!--v:lost-->4.6 × 10⁻⁵<!--/v-->.

## The model

The tests of [`core/test_orbits.py`](../core/test_orbits.py) check the parts of the model against limits that they must reproduce: the radial period of an orbit of small energy against the harmonic one, the time that the orbits of one energy spend at each distance against the uniform filling of the area that this energy reaches, the weights of the orbits against the thermal distribution of Eq. (A2), Eq. (1) integrated for an atom at rest against its relaxation curve, and the axial populations of the closure against the ⟨n⟩ they must give.

The incoherent treatment of the tones outside the coherent blocks requires every pair of them, other than the probe–control pair, to be far from a two-photon resonance (chapter 3, Appendix D). At the optimum, the smallest two-photon detuning among these pairs is <!--v:secular-->975<!--/v--> MHz, above the threshold of 5 MHz that the model enforces. The quasi-static description itself is tested in chapter 10, against single atoms followed along their orbits with the explicit time-dependent dynamics.
