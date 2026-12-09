# Chapter 4 validation

<!-- begin nav -->
[← 3. D1 manifold](../../03_d1_manifold/README.md) · [4. Single-laser tone generation](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [5. Zeeman and Stark shifts →](../../05_stark_zeeman/README.md)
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
| 38 | 3.2461 × 10⁻² |
| 42 | 3.2533 × 10⁻² |
| 46 | 3.2576 × 10⁻² |
<!-- end truncation -->

*Table V4.1. ⟨n⟩ after 10 ms against the number of axial levels.*

Removing four levels changes ⟨n⟩ after 10 ms by <!--v:change_below-->0.1<!--/v--> percent, and removing eight by <!--v:change_below8-->0.4<!--/v--> percent. The fraction of atoms lost in 10 ms is <!--v:lost-->8.5 × 10⁻⁶<!--/v-->. From the hotter initial temperature, whose thermal distribution reaches the top of the site, removing four levels changes ⟨n⟩ after 10 ms by <!--v:change_below_hotter-->0.5<!--/v--> percent. This measures the weight of the highest bound levels, which lie close to the top of the site and tunnel to the neighboring sites, and not a truncation of the basis.

## Numerical routes

<!-- begin routes -->
| check | result |
|---|---|
| emission pattern with 16 instead of 8 Gauss–Legendre nodes | relative change 8.7 × 10⁻¹⁰ of ⟨n⟩ after 10 ms |
| Krylov space of 36 instead of 24 vectors | relative change 2.5 × 10⁻¹⁰ of ⟨n⟩ after 10 ms |
| stationary state at 29 instead of 20 axial levels | relative change 2.4 × 10⁻³ of the stationary ⟨n⟩ |
| recomputation of the optimum from the stored settings | agreement within 10⁻⁶ |
<!-- end routes -->

*Table V4.2. Independent numerical routes at the optimum.*

## Model approximations

The incoherent treatment of the tones outside the coherent block requires every pair of them, other than the probe–control pair, to be far from a two-photon resonance (chapter 3, Appendix D). At the optimum, the smallest two-photon detuning among these pairs is <!--v:secular-->925<!--/v--> MHz, above the 5 MHz threshold that the model enforces.

The sidebands of the electro-optic modulator that the model omits, the lower first-order and the two second-order sidebands of both beams, are added as further tones at the optimum: ⟨n⟩ after 10 ms becomes <!--v:all_n10-->3.26 × 10⁻²<!--/v-->, against <!--v:n10-->3.3 × 10⁻²<!--/v--> with the carrier and the upper first-order sideband alone, a change of <!--v:sidebands_change-->+0.02<!--/v--> percent. The forward sideband of order n and the backward sideband of order n + 1 differ in frequency as the control and the probe do, so each such pair is two-photon resonant like the probe–control pair. The test adds them incoherently, and the largest Raman coupling of these pairs is <!--v:raman_ratio-->0.6<!--/v--> percent of that of the probe and the control.

The solver for the block-diagonal density matrix is tested in [`core/test_lindblad.py`](../../core/test_lindblad.py) against the solver for the full density matrix.

## Reproduction

```bash
cd 04_eom_aom
python run.py      # results/*.json for the three initial temperatures, below 0.2 GB per process, needs the results of chapter 3
python plots.py    # images/ and the generated tables and numbers of README.md and of the pages in details/
python checks.py   # one line PASS or FAIL per check
```
