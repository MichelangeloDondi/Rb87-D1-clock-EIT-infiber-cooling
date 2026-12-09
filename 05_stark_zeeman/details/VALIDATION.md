# Chapter 5 validation

<!-- begin nav -->
[← 4. Single-laser tone generation](../../04_eom_aom/README.md) · [5. Zeeman and Stark shifts](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [6. Second dark resonance →](../../06_second_dark_state/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Axial-motion truncation](#axial-motion-truncation) · [Numerical routes](#numerical-routes) · [Model approximations](#model-approximations) · [Reproduction](#reproduction)
<!-- end contents -->

Each number of the chapter is compared with a refined computation or with a model that removes one of its approximations. [`plots.py`](../plots.py) generates the tables below from [`results/`](../results/), and [`checks.py`](../checks.py) asserts every comparison. Unless stated otherwise, the values refer to the optimum for the default initial temperature after 10 ms.

## Axial-motion truncation

The quoted ⟨n⟩ after 10 ms retains the N = <!--v:N_kept-->46<!--/v--> bound levels of the lattice site (chapter 2), and a recoil into higher levels counts as loss. The test removes levels and never adds them, since added levels would lie above the top of the site.

<!-- begin truncation -->
| N | ⟨n⟩ after 10 ms |
|---|---|
| 38 | 2.5172 × 10⁻² |
| 42 | 2.5234 × 10⁻² |
| 46 | 2.5273 × 10⁻² |
<!-- end truncation -->

*Table V5.1. ⟨n⟩ after 10 ms against the number of axial levels.*

Removing four levels changes ⟨n⟩ after 10 ms by <!--v:change_below-->0.2<!--/v--> percent, and removing eight by <!--v:change_below8-->0.4<!--/v--> percent. The fraction of atoms lost in 10 ms is <!--v:lost-->9.1 × 10⁻⁶<!--/v-->. From the hotter initial temperature, whose thermal distribution reaches the top of the site, removing four levels changes ⟨n⟩ after 10 ms by <!--v:change_below_hotter-->0.5<!--/v--> percent. This measures the weight of the highest bound levels, which lie close to the top of the site and tunnel to the neighboring sites, and not a truncation of the basis.

## Numerical routes

<!-- begin routes -->
| check | result |
|---|---|
| emission pattern with 16 instead of 8 Gauss–Legendre nodes | relative change 2.4 × 10⁻⁹ of ⟨n⟩ after 10 ms |
| Krylov space of 36 instead of 24 vectors | relative change 1.0 × 10⁻⁹ of ⟨n⟩ after 10 ms |
| stationary state at 29 instead of 20 axial levels | relative change 2.3 × 10⁻³ of the stationary ⟨n⟩ |
| recomputation of the optimum from the stored settings | agreement within 10⁻⁶ |
<!-- end routes -->

*Table V5.2. Independent numerical routes at the optimum.*

## Model approximations

The incoherent treatment of the tones outside the coherent block requires every pair of them, other than the probe–control pair, to be far from a two-photon resonance (chapter 3, Appendix D). At the optimum, the smallest two-photon detuning among these pairs is <!--v:secular-->895<!--/v--> MHz, above the 5 MHz threshold that the model enforces.

The solver for the block-diagonal density matrix is tested in [`core/test_lindblad.py`](../../core/test_lindblad.py) against the solver for the full density matrix.

## Reproduction

```bash
cd 05_stark_zeeman
python run.py      # results/*.json for the three initial temperatures, below 0.2 GB per process, needs the results of chapter 4
python plots.py    # images/ and the generated tables and numbers of README.md and of the pages in details/
python checks.py   # one line PASS or FAIL per check
```
