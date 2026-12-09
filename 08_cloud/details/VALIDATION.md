# Chapter 8 validation

<!-- begin nav -->
[← 7. F′ = 1 interference](../../07_f1_interference/README.md) · [8. Frozen three-dimensional cloud](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [9. Radial motion →](../../09_radial_motion/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Axial-motion truncation](#axial-motion-truncation) · [Numerical routes](#numerical-routes) · [Model approximations](#model-approximations) · [Reproduction](#reproduction)
<!-- end contents -->

Each number of the chapter is compared with a refined computation or with a model that removes one of its approximations. The tables below are generated from [`results/`](../results/) by [`plots.py`](../plots.py), and [`checks.py`](../checks.py) asserts every comparison. Unless stated otherwise, the values refer to the optimum for the default initial temperature after 10 ms, for the whole cloud. The truncation tests remove the same number of levels at every radius.

## Axial-motion truncation

The quoted ⟨n⟩ after 10 ms retains the N = <!--v:N_kept-->46<!--/v--> bound levels of the lattice site (chapter 2). A recoil into higher levels is counted as loss. The test removes levels and never adds them, since added levels would lie above the top of the site.

<!-- begin truncation -->
| N | ⟨n⟩ after 10 ms |
|---|---|
| 38 | 9.2512 × 10⁻² |
| 42 | 9.7349 × 10⁻² |
| 46 | 1.0396 × 10⁻¹ |
<!-- end truncation -->

*Table V8.1. ⟨n⟩ after 10 ms against the number of axial levels.*

Removing four levels changes ⟨n⟩ after 10 ms by <!--v:change_below-->6.4<!--/v--> percent, and removing eight by <!--v:change_below8-->11.0<!--/v--> percent. The fraction of atoms lost in 10 ms is <!--v:lost-->5.7 × 10⁻³<!--/v-->. For the cloud these tests measure the loss of hot atoms from the shallow outer sites, whose few bound levels the removal cuts by a large fraction, and not the convergence of a basis, since every site keeps all its bound levels, and [`checks.py`](../checks.py) therefore reports them without bounding them.

## Numerical routes

<!-- begin routes -->
| check | result |
|---|---|
| emission pattern with 16 instead of 8 Gauss–Legendre nodes | relative change 2.9 × 10⁻¹⁰ of ⟨n⟩ after 10 ms |
| Krylov space of 36 instead of 24 vectors | relative change 1.5 × 10⁻¹¹ of ⟨n⟩ after 10 ms |
| stationary state at 29 instead of 20 axial levels | relative change 4.2 × 10⁻⁴ of the stationary ⟨n⟩ |
| recomputation of the optimum from the stored settings | agreement within 10⁻⁶ |
| radial quadrature of the cloud with 12 instead of 6 radii | relative change 1.6 × 10⁻³ of ⟨n⟩ after 10 ms and 2.2 × 10⁻⁴ of the stationary ⟨n⟩ |
<!-- end routes -->

*Table V8.2. Independent numerical routes at the optimum.*

## Model approximations

The incoherent treatment of the tones outside the coherent blocks requires every pair of them, other than the probe–control pair, to be far from a two-photon resonance (chapter 3, Appendix D). At the optimum, the smallest two-photon detuning among these pairs is <!--v:secular-->936<!--/v--> MHz, above the threshold of 5 MHz that the model enforces.

The cloud model is tested in [`core/test_cloud.py`](../../core/test_cloud.py): an atom on the axis of the cloud reproduces the atom of chapter 7, the radial weights are normalized, and the mean radius of the cloud changes by less than 10⁻³ between six and twelve quadrature points. Between them, ⟨n⟩ of the cloud changes as the last row of Table V8.2 gives. The solver for the block-diagonal density matrix is tested in [`core/test_lindblad.py`](../../core/test_lindblad.py) against the solver for the full density matrix.

## Reproduction

```bash
cd 08_cloud
python run.py      # results/*.json for the default initial temperature, below 0.5 GB per process, needs the results of chapter 7
python plots.py    # images/ and the generated tables and numbers of README.md and of the pages in details/
python checks.py   # one line PASS or FAIL per check
```
