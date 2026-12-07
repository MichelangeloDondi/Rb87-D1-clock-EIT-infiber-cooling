# Chapter 9 validation

Each number of the chapter is compared with a refined computation or with a model that removes one of its approximations. The tables below are generated from [`results/`](results/) by [`plots.py`](plots.py), and [`checks.py`](checks.py) asserts every comparison. Unless stated otherwise, the values refer to the optimum of the default start after 10 ms, for the whole cloud; the truncation tests remove the same number of levels at every radius.

## Axial-motion truncation

The quoted ⟨n⟩ after 10 ms retains the N = <!--v:N_kept-->46<!--/v--> bound levels of the lattice site (chapter 2); a recoil into higher levels is counted as loss. The test removes levels and never adds them, since added levels would lie above the top of the site.

<!-- begin truncation -->
| N | ⟨n⟩ after 10 ms |
|---|---|
| 38 | 8.1151 × 10⁻² |
| 42 | 8.1201 × 10⁻² |
| 46 | 8.1247 × 10⁻² |
<!-- end truncation -->

*Table V9.1. ⟨n⟩ after 10 ms against the number of axial levels.*

Removing four levels changes ⟨n⟩ after 10 ms by <!--v:change_below-->0.1<!--/v--> percent, and removing eight by <!--v:change_below8-->0.1<!--/v--> percent. The fraction of atoms lost in 10 ms is <!--v:lost-->1.1 × 10⁻³<!--/v-->. For the cloud these tests measure the loss of hot atoms from the shallow outer sites, whose few bound levels the removal cuts by a large fraction, rather than the convergence of a basis, since every site keeps all its bound levels; [`checks.py`](checks.py) therefore reports them without bounding them.

## Numerical routes

<!-- begin routes -->
| check | result |
|---|---|
| emission pattern with 16 instead of 8 Gauss–Legendre nodes | relative change 8.4 × 10⁻¹¹ of ⟨n⟩ after 10 ms |
| Krylov space of 36 instead of 24 vectors | relative change 5.3 × 10⁻¹¹ of ⟨n⟩ after 10 ms |
| stationary state at 29 instead of 20 axial levels | relative change 1.7 × 10⁻⁵ of the stationary ⟨n⟩ |
| recomputation of the optimum from the stored settings | agreement within 10⁻⁶ |
<!-- end routes -->

*Table V9.2. Independent numerical routes at the optimum.*

## Model approximations

The incoherent treatment of the tones outside the coherent blocks requires every pair of them, other than the probe–control pair, to be far from a two-photon resonance (chapter 3, Appendix D). At the optimum, the smallest two-photon detuning among these pairs is <!--v:secular-->975<!--/v--> MHz, above the threshold of 5 MHz that the model enforces.

The orbit average is tested in [`core/test_cloud.py`](../core/test_cloud.py): the average of a generator with itself is the generator, the average of two generators acts as the weighted sum of their actions, and the weights of the energies and of the radii of each orbit are normalized. The solver for the block-diagonal density matrix is tested in [`core/test_lindblad.py`](../core/test_lindblad.py) against the solver for the full density matrix.
