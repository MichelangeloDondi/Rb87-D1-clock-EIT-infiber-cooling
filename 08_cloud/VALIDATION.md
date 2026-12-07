# Chapter 8 validation

Each number of the chapter is compared with a refined computation or with a model that removes one of its approximations. The tables below are generated from [`results/`](results/) by [`plots.py`](plots.py), and [`checks.py`](checks.py) asserts every comparison. Unless stated otherwise, the values refer to the optimum of the default start after 10 ms, for the whole cloud; the truncation tests remove the same number of levels at every radius.

## Axial-motion truncation

The quoted ⟨n⟩ after 10 ms retains the N = <!--v:N_kept-->46<!--/v--> bound levels of the lattice site (chapter 2); a recoil into higher levels is counted as loss. The test removes levels and never adds them, since added levels would lie above the top of the site.

<!-- begin truncation -->
| N | ⟨n⟩ after 10 ms |
|---|---|
| 38 | 1.1406 × 10⁻¹ |
| 42 | 1.2054 × 10⁻¹ |
| 46 | 1.2940 × 10⁻¹ |
<!-- end truncation -->

*Table V8.1. ⟨n⟩ after 10 ms against the number of axial levels.*

Removing four levels changes ⟨n⟩ after 10 ms by <!--v:change_below-->6.8<!--/v--> percent, and removing eight by <!--v:change_below8-->11.9<!--/v--> percent. The fraction of atoms lost in 10 ms is <!--v:lost-->8.4 × 10⁻³<!--/v-->. For the cloud these tests measure the loss of hot atoms from the shallow outer sites, whose few bound levels the removal cuts by a large fraction, rather than the convergence of a basis, since every site keeps all its bound levels; [`checks.py`](checks.py) therefore reports them without bounding them.

## Numerical routes

<!-- begin routes -->
| check | result |
|---|---|
| emission pattern with 16 instead of 8 Gauss–Legendre nodes | relative change 3.3 × 10⁻¹⁰ of ⟨n⟩ after 10 ms |
| Krylov space of 36 instead of 24 vectors | relative change 6.0 × 10⁻¹² of ⟨n⟩ after 10 ms |
| stationary state at 29 instead of 20 axial levels | relative change 1.7 × 10⁻⁴ of the stationary ⟨n⟩ |
| recomputation of the optimum from the stored settings | agreement within 10⁻⁶ |
<!-- end routes -->

*Table V8.2. Independent numerical routes at the optimum.*

## Model approximations

The incoherent treatment of the tones outside the coherent blocks requires every pair of them, other than the probe–control pair, to be far from a two-photon resonance (chapter 3, Appendix D). At the optimum, the smallest two-photon detuning among these pairs is <!--v:secular-->975<!--/v--> MHz, above the threshold of 5 MHz that the model enforces.

The cloud model is tested in [`core/test_cloud.py`](../core/test_cloud.py): an atom on the axis of the cloud reproduces the atom of chapter 7, the radial weights are normalized, and the mean radius of the cloud changes by less than 10⁻³ between six and twelve quadrature points. The solver for the block-diagonal density matrix is tested in [`core/test_lindblad.py`](../core/test_lindblad.py) against the solver for the full density matrix.
