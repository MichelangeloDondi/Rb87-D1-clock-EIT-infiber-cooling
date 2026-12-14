# Chapter 5 validation

<!-- begin nav -->
[← 4. Single-laser tone generation](../04_eom_aom/README.md) · [5. Zeeman and Stark shifts](README.md) · [All chapters](../README.md#cooling-models-and-numerical-results) · [Index](../INDEX.md) · [6. Second dark resonance →](../06_second_dark_state/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Axial-motion truncation](#axial-motion-truncation) · [Numerical routes](#numerical-routes) · [Model approximations](#model-approximations) · [Reproduction](#reproduction)
<!-- end contents -->

Each number of the chapter is compared with a refined computation or with a model that removes one of its approximations. [`plots.py`](plots.py) draws the figures below from [`results/`](results), and [`checks.py`](checks.py) asserts every comparison. Unless stated otherwise, the values refer to the optimum for the initial temperature of 200/30 µK after 10 ms.

## Axial-motion truncation

The quoted ⟨n⟩ after 10 ms retains the N = <!--v:N_kept-->46<!--/v--> bound levels of the lattice site (chapter 2), and a recoil into higher levels counts as loss. The test removes levels and never adds them, since added levels would lie above the top of the site.

<!-- begin truncation -->
![Convergence in the axial levels](images/figV1_truncation.png)

*__Fig. V5.1. Convergence in the axial levels.__ (a) ⟨n⟩ after 10 ms at the optimum of each initial temperature with 38, 42 and 46 axial levels. (b) Its relative change from its value with N = 46.*
<!-- end truncation -->

Removing four levels changes ⟨n⟩ after 10 ms by <!--v:change_below-->0.2<!--/v--> percent, and removing eight by <!--v:change_below8-->0.4<!--/v--> percent. The fraction of atoms lost in 10 ms is <!--v:lost-->9.1 × 10⁻⁶<!--/v-->. From the initial temperature of 400/60 µK, removing four levels changes ⟨n⟩ after 10 ms by <!--v:change_below_hotter-->0.5<!--/v--> percent. Its thermal distribution reaches the top of the site. This measures the weight of the highest bound levels and not a truncation of the basis. These levels lie close to the top of the site and tunnel to the neighboring sites.

## Numerical routes

<!-- begin routes -->
![Independent numerical routes](images/figV2_routes.png)

*__Fig. V5.2. Independent numerical routes.__ The relative change of ⟨n⟩ after 10 ms with 16 instead of 8 Gauss–Legendre nodes of the emission pattern and with a Krylov space of 36 instead of 24 vectors. The relative change of the stationary ⟨n⟩ with 29 instead of 20 axial levels. The changes are shown at the optimum of each initial temperature, on a logarithmic scale.*
<!-- end routes -->

The largest relative change of a route is below <!--v:routes_largest-->3 × 10⁻³<!--/v-->. [`checks.py`](checks.py) also recomputes ⟨n⟩ after 10 ms at the stored settings of the optimum for 200/30 µK, and requires agreement with the stored value within 10⁻⁶.

## Model approximations

The incoherent treatment of the tones outside the coherent block requires every pair of them to be far from a two-photon resonance (Appendix D of chapter 3). The probe–control pair is the exception. At the optimum the smallest two-photon detuning among these pairs is <!--v:secular-->895<!--/v--> MHz. This is above the 5 MHz threshold that the model enforces.

The solver for the block-diagonal density matrix is tested in [`core/test_lindblad.py`](../core/test_lindblad.py) against the solver for the full density matrix.

## Reproduction

```bash
cd 05_stark_zeeman
python run.py      # results/*.json for the initial temperatures of 100/15, 200/30 and 400/60 µK, below 0.2 GB per process, needs the results of chapter 4
python plots.py    # images/ and the generated tables and numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```
