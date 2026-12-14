# Chapter 4 validation

<!-- begin nav -->
[← 3. D1 manifold](../03_d1_manifold/README.md) · [4. Single-laser tone generation](README.md) · [All chapters](../README.md#cooling-models-and-numerical-results) · [Index](../INDEX.md) · [5. Zeeman and Stark shifts →](../05_stark_zeeman/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Axial-motion truncation](#axial-motion-truncation) · [Numerical routes](#numerical-routes) · [Model approximations](#model-approximations) · [Reproduction](#reproduction)
<!-- end contents -->

Each number of the chapter is compared with a refined computation or with a model that removes one of its approximations. [`plots.py`](plots.py) draws the figures below from [`results/`](results), and [`checks.py`](checks.py) asserts every comparison. Unless stated otherwise, the values refer to the optimum for the initial temperature of 200/30 µK after 10 ms.

## Axial-motion truncation

The quoted ⟨n⟩ after 10 ms retains the N = <!--v:N_kept-->46<!--/v--> bound levels of the lattice site (chapter 2), and a recoil into higher levels counts as loss. The test removes levels and never adds them, since added levels would lie above the top of the site.

<!-- begin truncation -->
![Convergence in the axial levels](images/figV1_truncation.png)

*__Fig. V4.1. Convergence in the axial levels.__ (a) ⟨n⟩ after 10 ms at the optimum of each initial temperature with 38, 42 and 46 axial levels. (b) Its relative change from its value with N = 46.*
<!-- end truncation -->

Removing four levels changes ⟨n⟩ after 10 ms by <!--v:change_below-->0.1<!--/v--> percent, and removing eight by <!--v:change_below8-->0.4<!--/v--> percent. The fraction of atoms lost in 10 ms is <!--v:lost-->8.5 × 10⁻⁶<!--/v-->. From the initial temperature of 400/60 µK, removing four levels changes ⟨n⟩ after 10 ms by <!--v:change_below_hotter-->0.5<!--/v--> percent. Its thermal distribution reaches the top of the site. This measures the weight of the highest bound levels and not a truncation of the basis. These levels lie close to the top of the site and tunnel to the neighboring sites.

## Numerical routes

<!-- begin routes -->
![Independent numerical routes](images/figV2_routes.png)

*__Fig. V4.2. Independent numerical routes.__ The relative change of ⟨n⟩ after 10 ms with 16 instead of 8 Gauss–Legendre nodes of the emission pattern and with a Krylov space of 36 instead of 24 vectors. The relative change of the stationary ⟨n⟩ with 29 instead of 20 axial levels. The changes are shown at the optimum of each initial temperature, on a logarithmic scale.*
<!-- end routes -->

The largest relative change of a route is below <!--v:routes_largest-->3 × 10⁻³<!--/v-->. [`checks.py`](checks.py) also recomputes ⟨n⟩ after 10 ms at the stored settings of the optimum for 200/30 µK, and requires agreement with the stored value within 10⁻⁶.

## Model approximations

The incoherent treatment of the tones outside the coherent block requires every pair of them to be far from a two-photon resonance (Appendix D of chapter 3). The probe–control pair is the exception. At the optimum the smallest two-photon detuning among these pairs is <!--v:secular-->925<!--/v--> MHz. This is above the 5 MHz threshold that the model enforces.

The sidebands of the electro-optic modulator (EOM) that the model omits are the lower first-order and the two second-order sidebands of both beams. They are added as further tones at the optimum. Then ⟨n⟩ after 10 ms becomes <!--v:all_n10-->3.26 × 10⁻²<!--/v-->, against <!--v:n10-->3.3 × 10⁻²<!--/v--> with the carrier and the upper first-order sideband alone. This is a change of <!--v:sidebands_change-->+0.02<!--/v--> percent. The forward sideband of order n and the backward sideband of order n + 1 differ in frequency as the control and the probe do. Each such pair is therefore two-photon resonant like the probe–control pair. The test adds them incoherently, and the largest Raman coupling of these pairs is <!--v:raman_ratio-->0.6<!--/v--> percent of that of the probe and the control.

The second Λ system |1,0⟩–|2′,+1⟩–|2,+2⟩ is treated incoherently through the rates and light shifts of its transitions. Without a field it is two-photon resonant together with the clock pair, so that its own dark state holds atoms that this treatment returns to the clock pair. Chapter 5 moves to the clock field, which shifts that resonance 4.5 MHz away. Chapter 6 treats the second system coherently.

The solver for the block-diagonal density matrix is tested in [`core/test_lindblad.py`](../core/test_lindblad.py) against the solver for the full density matrix.

## Reproduction

```bash
cd 04_eom_aom
python run.py      # results/*.json for the initial temperatures of 100/15, 200/30 and 400/60 µK, below 0.2 GB per process, needs the results of chapter 3
python plots.py    # images/ and the generated tables and numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```
