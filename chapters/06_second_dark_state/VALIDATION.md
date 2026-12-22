# Chapter 6 validation

<!-- begin nav -->
[← 5. Zeeman and Stark shifts](../05_stark_zeeman/README.md) · [6. Second dark resonance](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [7. F′ = 1 interference →](../07_f1_interference/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Axial-motion truncation](#axial-motion-truncation) · [Numerical routes](#numerical-routes) · [Independent code](#independent-code) · [Refinement of the field and the two-photon detuning](#refinement-of-the-field-and-the-two-photon-detuning) · [Model approximations](#model-approximations) · [Reproduction](#reproduction)
<!-- end contents -->

Each number of the chapter is compared with a refined computation or with a model that removes one of its approximations. The figures below are drawn from [`results/`](results) by [`plots.py`](plots.py), and [`checks.py`](checks.py) asserts every comparison. Unless stated otherwise, the values refer to the optimum for the initial temperature of 200/30 µK after 10 ms.

## Axial-motion truncation

The quoted ⟨n⟩ after 10 ms retains the N = <!--v:N_kept-->46<!--/v--> bound levels of the lattice site (chapter 2). A recoil into higher levels is counted as loss. The test removes levels and never adds them, since added levels would lie above the top of the site.

<!-- begin truncation -->
![Convergence in the axial levels](images/figV1_truncation.png)

*__Fig. V6.1. Convergence in the axial levels.__ (a) ⟨n⟩ after 10 ms at the optimum of each initial temperature with 38, 42 and 46 axial levels. (b) Its relative change from its value with N = 46.*
<!-- end truncation -->

Removing four levels changes ⟨n⟩ after 10 ms by <!--v:change_below-->less than 0.05<!--/v--> percent. Removing eight changes it by <!--v:change_below8-->less than 0.05<!--/v--> percent. The fraction of atoms lost in 10 ms is <!--v:lost-->6.0 × 10⁻⁸<!--/v-->. Consider the initial temperature of 400/60 µK, whose thermal distribution reaches the top of the site. Removing four levels there changes ⟨n⟩ after 10 ms by <!--v:change_below_hotter-->0.2<!--/v--> percent. This change measures the weight of the highest bound levels. These levels lie close to the top of the site and tunnel to the neighboring sites. It is not a truncation of the basis.

## Numerical routes

<!-- begin routes -->
![Independent numerical routes](images/figV2_routes.png)

*__Fig. V6.2. Independent numerical routes.__ The relative change of ⟨n⟩ after 10 ms with 16 instead of 8 Gauss–Legendre nodes of the emission pattern and with a Krylov space of 36 instead of 24 vectors. The relative change of the stationary ⟨n⟩ with 29 instead of 20 axial levels. The changes are shown at the optimum of each initial temperature, on a logarithmic scale.*
<!-- end routes -->

The largest relative change of a route is below <!--v:routes_largest-->3 × 10⁻⁷<!--/v-->. [`checks.py`](checks.py) also recomputes ⟨n⟩ after 10 ms at the stored settings of the optimum for 200/30 µK, and requires agreement with the stored value within 10⁻⁶.

## Independent code

[`core/published.py`](../../core/published.py) recomputes the stationary state of this chapter with ten axial levels. It is written from scratch and uses none of the other modules. The table compares the two ([`core/test_published.py`](../../core/test_published.py)).

| Quantity | Largest difference |
|---|---|
| energies of the sixteen sublevels in the field and the lattice light | below 1 kHz |
| stationary ⟨n⟩ | below 0.1 percent |
| population of a ground sublevel | below 0.001 |

## Refinement of the field and the two-photon detuning

The search of the optimum stops when its steps fall below 10 mG in the field and 0.2 kHz in δ_eff. The search is repeated with these two coordinates alone, starting from the minima of the stored scans. Its tolerances are <!--v:refine_B_tol-->1<!--/v--> mG and <!--v:refine_d_tol-->0.05<!--/v--> kHz (`run.py refine`, <!--v:refine_evals-->49<!--/v--> evaluations). The field moves from <!--v:refine_B0-->+52 mG<!--/v--> to <!--v:refine_B-->+54.8 mG<!--/v-->. The detuning δ_eff moves from <!--v:refine_d0-->−4.22<!--/v--> to <!--v:refine_d-->−1.02<!--/v--> kHz. The combined move <!--v:refine_sign-->lowers<!--/v--> ⟨n⟩ after 10 ms by <!--v:refine_change-->0.5<!--/v--> percent. The pages quote the optimum of the search, whose ⟨n⟩ is within this change of the refined one.

## Model approximations

The incoherent treatment of the tones outside the coherent blocks requires every other pair of tones to be far from a two-photon resonance (Appendix D of chapter 3). The probe–control pair is the exception. At the optimum the smallest two-photon detuning among these pairs is <!--v:secular-->984<!--/v--> MHz. This lies above the threshold of 5 MHz that the model enforces.

The two coherent blocks are tested in [`core/test_d1.py`](../../core/test_d1.py). With the blocks given in either order the ground populations agree within 10⁻¹⁰, at zero field and at the clock field. The coherent second Λ system holds more population outside the clock pair at zero field than at the clock field, as its dark state requires. The solver for the block-diagonal density matrix is tested in [`core/test_lindblad.py`](../../core/test_lindblad.py) against the solver for the full density matrix.

## Reproduction

```bash
cd chapters/06_second_dark_state
python run.py      # results/*.json for the initial temperatures of 100/15, 200/30 and 400/60 µK, below 0.3 GB per process, needs the results of chapter 5
python plots.py    # images/ and the generated tables and numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```
