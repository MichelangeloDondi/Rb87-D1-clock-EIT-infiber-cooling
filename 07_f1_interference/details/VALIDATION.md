# Chapter 7 validation

<!-- begin nav -->
[← 6. Second dark resonance](../../06_second_dark_state/README.md) · [7. F′ = 1 interference](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [8. Frozen three-dimensional cloud →](../../08_cloud/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Axial-motion truncation](#axial-motion-truncation) · [Numerical routes](#numerical-routes) · [Model approximations](#model-approximations) · [Reproduction](#reproduction)
<!-- end contents -->

Each number of the chapter is compared with a refined computation or with a model that removes one of its approximations. The tables below are generated from [`results/`](../results/) by [`plots.py`](../plots.py), and [`checks.py`](../checks.py) asserts every comparison. Unless stated otherwise, the values refer to the optimum for the default initial temperature after 10 ms.

## Axial-motion truncation

The quoted ⟨n⟩ after 10 ms retains the N = <!--v:N_kept-->46<!--/v--> bound levels of the lattice site (chapter 2). A recoil into higher levels is counted as loss. The test removes levels and never adds them, since added levels would lie above the top of the site.

<!-- begin truncation -->
| N | ⟨n⟩ after 10 ms |
|---|---|
| 38 | 5.1722 × 10⁻³ |
| 42 | 5.1725 × 10⁻³ |
| 46 | 5.1727 × 10⁻³ |
<!-- end truncation -->

*Table V7.1. ⟨n⟩ after 10 ms against the number of axial levels.*

Removing four levels changes ⟨n⟩ after 10 ms by <!--v:change_below-->less than 0.05<!--/v--> percent, and removing eight by <!--v:change_below8-->less than 0.05<!--/v--> percent. The fraction of atoms lost in 10 ms is <!--v:lost-->6.2 × 10⁻⁸<!--/v-->. From the hotter initial temperature, whose thermal distribution reaches the top of the site, removing four levels changes ⟨n⟩ after 10 ms by <!--v:change_below_hotter-->0.2<!--/v--> percent. This measures the weight of the highest bound levels, which lie close to the top of the site and tunnel to the neighboring sites, and not a truncation of the basis.

## Numerical routes

<!-- begin routes -->
| check | result |
|---|---|
| emission pattern with 16 instead of 8 Gauss–Legendre nodes | relative change 3.3 × 10⁻⁹ of ⟨n⟩ after 10 ms |
| Krylov space of 36 instead of 24 vectors | relative change 9.1 × 10⁻⁹ of ⟨n⟩ after 10 ms |
| stationary state at 29 instead of 20 axial levels | relative change 1.5 × 10⁻⁷ of the stationary ⟨n⟩ |
| recomputation of the optimum from the stored settings | agreement within 10⁻⁶ |
<!-- end routes -->

*Table V7.2. Independent numerical routes at the optimum.*

## Model approximations

The incoherent treatment of the tones outside the coherent blocks requires every pair of them, other than the probe–control pair, to be far from a two-photon resonance (chapter 3, Appendix D). At the optimum, the smallest two-photon detuning among these pairs is <!--v:secular-->975<!--/v--> MHz, above the threshold of 5 MHz that the model enforces.

The two coherent blocks, each with an excited sublevel of F′ = 2 and one of F′ = 1, are tested in [`core/test_d1.py`](../../core/test_d1.py): with the blocks given in either order the ground populations agree within 10⁻¹⁰. The solver for the block-diagonal density matrix is tested in [`core/test_lindblad.py`](../../core/test_lindblad.py) against the solver for the full density matrix.

## Reproduction

```bash
cd 07_f1_interference
python run.py      # results/*.json for the three initial temperatures, below 0.5 GB per process, needs the results of chapter 6
python plots.py    # images/ and the generated tables and numbers of README.md and of the pages in details/
python checks.py   # one line PASS or FAIL per check
```
