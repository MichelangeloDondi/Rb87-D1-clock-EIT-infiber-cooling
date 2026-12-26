# Chapter 8 validation

<!-- begin nav -->
[← 7. F′ = 1 interference](../07_f1_interference/README.md) · [8. Frozen three-dimensional cloud](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [9. Radial motion →](../09_radial_motion/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Axial-motion truncation](#axial-motion-truncation) · [Numerical routes](#numerical-routes) · [Model approximations](#model-approximations) · [Reproduction](#reproduction)
<!-- end contents -->

Each number of the chapter is compared with a refined computation or with a model that removes one of its approximations. The figures below are drawn from [`results/`](results) by [`plots.py`](plots.py), and [`checks.py`](checks.py) asserts every comparison. Unless stated otherwise, the values refer to the optimum for the initial temperature of 200/30 µK after 10 ms for the whole cloud. The truncation tests remove the same number of levels at every radius.

## Axial-motion truncation

The quoted ⟨n⟩ after 10 ms retains the N = <!--v:N_kept-->46<!--/v--> bound levels of the lattice site (chapter 2). A recoil into higher levels is counted as loss. The test removes levels and never adds them, since added levels would lie above the top of the site.

<!-- begin truncation -->
![Convergence in the axial levels](images/figV1_truncation.png)

*__Fig. V8.1. Convergence in the axial levels.__ (a) ⟨n⟩ after 10 ms at the optimum for 200/30 µK with 38, 42 and 46 axial levels. (b) Its relative change from its value with N = 46.*
<!-- end truncation -->

Removing four levels changes ⟨n⟩ after 10 ms by <!--v:change_below-->6.4<!--/v--> percent, and removing eight by <!--v:change_below8-->11.0<!--/v--> percent. The fraction of atoms lost in 10 ms is <!--v:lost-->5.7 × 10⁻³<!--/v-->. For the cloud these tests measure the loss of hot atoms from the shallow outer sites. The removal cuts the few bound levels of these sites by a large fraction. The tests do not measure the convergence of a basis, since every site keeps all its bound levels. [`checks.py`](checks.py) therefore reports them without bounding them.

## Numerical routes

<!-- begin routes -->
![Independent numerical routes](images/figV2_routes.png)

*__Fig. V8.2. Independent numerical routes.__ The relative change of ⟨n⟩ after 10 ms with 16 in place of 8 Gauss–Legendre nodes of the emission pattern and with a Krylov space of 36 in place of 24 vectors. Its relative change with a radial quadrature of the cloud on 12 in place of 6 radii. The relative change of the stationary ⟨n⟩ with 29 in place of 20 axial levels. The changes are shown at the optimum for 200/30 µK, on a logarithmic scale.*
<!-- end routes -->

The largest relative change of a route is below <!--v:routes_largest-->2 × 10⁻³<!--/v-->. [`checks.py`](checks.py) also recomputes ⟨n⟩ after 10 ms at the stored settings of the optimum for 200/30 µK, and requires agreement with the stored value within 10⁻⁶.

## Model approximations

The tones outside the coherent blocks are treated incoherently. This treatment requires every pair of them other than the probe–control pair to be far from a two-photon resonance (Appendix D of chapter 3). At the optimum the smallest two-photon detuning among these pairs is <!--v:secular-->936<!--/v--> MHz. This is above the threshold of 5 MHz that the model enforces.

The cloud model is tested in [`core/test_cloud.py`](../../core/test_cloud.py). An atom on the axis of the cloud reproduces the atom of chapter 7. The radial weights are normalized. The mean radius of the cloud changes by less than 10⁻³ between six and twelve quadrature points. Between them, ⟨n⟩ of the cloud changes as the last row of Fig. V8.2 gives. The solver for the block-diagonal density matrix is tested in [`core/test_lindblad.py`](../../core/test_lindblad.py) against the solver for the full density matrix.

## Reproduction

```bash
cd chapters/08_cloud
python run.py      # results/*.json for the initial temperature of 200/30 µK, below 0.5 GB per process, needs the results of chapter 7
python plots.py    # images/ and the generated tables and numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```
