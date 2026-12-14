# Chapter 7 validation

<!-- begin nav -->
[← 6. Second dark resonance](../06_second_dark_state/README.md) · [7. F′ = 1 interference](README.md) · [All chapters](../README.md#cooling-models-and-numerical-results) · [Index](../INDEX.md) · [8. Frozen three-dimensional cloud →](../08_cloud/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Axial-motion truncation](#axial-motion-truncation) · [Numerical routes](#numerical-routes) · [Refinement of the field and the two-photon detuning](#refinement-of-the-field-and-the-two-photon-detuning) · [Model approximations](#model-approximations) · [Reproduction](#reproduction)
<!-- end contents -->

Each number of the chapter is compared with a refined computation or with a model that removes one of its approximations. The figures below are drawn from [`results/`](results) by [`plots.py`](plots.py), and [`checks.py`](checks.py) asserts every comparison. Unless stated otherwise, the values refer to the optimum for the initial temperature of 200/30 µK after 10 ms.

## Axial-motion truncation

The quoted ⟨n⟩ after 10 ms retains the N = <!--v:N_kept-->46<!--/v--> bound levels of the lattice site (chapter 2). A recoil into higher levels is counted as loss. The test removes levels and never adds them, since added levels would lie above the top of the site.

<!-- begin truncation -->
![Convergence in the axial levels](images/figV1_truncation.png)

*__Fig. V7.1. Convergence in the axial levels.__ (a) ⟨n⟩ after 10 ms at the optimum of each initial temperature with 38, 42 and 46 axial levels. (b) Its relative change from its value with N = 46.*
<!-- end truncation -->

Removing four levels changes ⟨n⟩ after 10 ms by <!--v:change_below-->less than 0.05<!--/v--> percent, and removing eight by <!--v:change_below8-->less than 0.05<!--/v--> percent (Fig. V7.1b). The fraction of atoms lost in 10 ms is <!--v:lost-->6.2 × 10⁻⁸<!--/v-->. The thermal distribution from the initial temperature of 400/60 µK reaches the top of the site. For this start, removing four levels changes ⟨n⟩ after 10 ms by <!--v:change_below_hotter-->0.2<!--/v--> percent. This measures the weight of the highest bound levels, and not a truncation of the basis. These levels lie close to the top of the site and tunnel to the neighboring sites.

## Numerical routes

<!-- begin routes -->
![Independent numerical routes](images/figV2_routes.png)

*__Fig. V7.2. Independent numerical routes.__ The relative change of ⟨n⟩ after 10 ms with 16 instead of 8 Gauss–Legendre nodes of the emission pattern and with a Krylov space of 36 instead of 24 vectors. The relative change of the stationary ⟨n⟩ with 29 instead of 20 axial levels. The changes are shown at the optimum of each initial temperature, on a logarithmic scale.*
<!-- end routes -->

The largest relative change of a route is below <!--v:routes_largest-->3 × 10⁻⁷<!--/v-->. [`checks.py`](checks.py) also recomputes ⟨n⟩ after 10 ms at the stored settings of the optimum for 200/30 µK, and requires agreement with the stored value within 10⁻⁶.

## Refinement of the field and the two-photon detuning

The search of the optimum stops when its steps fall below 10 mG in the field and 0.2 kHz in δ_eff. The two coordinates are searched again alone, starting from the minima of the stored scans. The search runs to <!--v:refine_B_tol-->1<!--/v--> mG and <!--v:refine_d_tol-->0.05<!--/v--> kHz (`run.py refine`, <!--v:refine_evals-->21<!--/v--> evaluations). The field then moves from <!--v:refine_B0-->+59 mG<!--/v--> to <!--v:refine_B-->+59.7 mG<!--/v--> and δ_eff from <!--v:refine_d0-->+25.77<!--/v--> to <!--v:refine_d-->+29.38<!--/v--> kHz, which <!--v:refine_sign-->lowers<!--/v--> ⟨n⟩ after 10 ms by <!--v:refine_change-->0.2<!--/v--> percent. The pages quote the optimum of the search, whose ⟨n⟩ is within this change of the refined one.

## Model approximations

The tones outside the coherent blocks are treated incoherently. This requires that every pair of them be far from a two-photon resonance, apart from the probe–control pair (Appendix D of chapter 3). At the optimum the smallest two-photon detuning among these pairs is <!--v:secular-->975<!--/v--> MHz, above the threshold of 5 MHz that the model enforces.

Each of the two coherent blocks holds an excited sublevel of F′ = 2 and one of F′ = 1. The blocks are tested in [`core/test_d1.py`](../core/test_d1.py). With the blocks given in either order the ground populations agree within 10⁻¹⁰. The solver for the block-diagonal density matrix is tested in [`core/test_lindblad.py`](../core/test_lindblad.py) against the solver for the full density matrix.

## Reproduction

```bash
cd 07_f1_interference
python run.py      # results/*.json for the initial temperatures of 100/15, 200/30 and 400/60 µK, below 0.5 GB per process, needs the results of chapter 6
python plots.py    # images/ and the generated tables and numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```
