# Chapter 2 validation

<!-- begin nav -->
[← 1. Three-level model](../01_three_level/README.md) · [2. Lattice-site motion](README.md) · [All chapters](../README.md#cooling-models-and-numerical-results) · [Index](../INDEX.md) · [3. D1 manifold →](../03_d1_manifold/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Site spectrum](#site-spectrum) · [Axial-motion truncation](#axial-motion-truncation) · [Numerical routes](#numerical-routes) · [Reproduction](#reproduction)
<!-- end contents -->

Each number of the chapter is compared with a refined computation or with an independent one. [`plots.py`](plots.py) draws the figures below from [`results/`](results), and [`checks.py`](checks.py) asserts every comparison. Unless stated otherwise, the values refer to the optimum for the initial temperature of 200/30 µK after 10 ms.

## Site spectrum

The tests of [`core/test_motion.py`](../core/test_motion.py) compare the spectrum of the site with perturbation theory and with a larger basis. For n ≤ 6 the red sidebands agree within <!--v:pert_dev-->0.40<!--/v--> kHz with ħω_z − nE_r of Eq. (A2). The N = <!--v:N_lattice-->46<!--/v--> kept levels are selected as those converged within 1 Hz in a basis one and a half times as large as the one used. They remain converged in a basis twice as large. Their number agrees with the semiclassical count within two, and the recoil operator of the position grid reproduces the exact matrix elements in the harmonic basis to 10⁻¹⁰.

## Axial-motion truncation

The quoted ⟨n⟩ after 10 ms retains the N = <!--v:N_kept-->46<!--/v--> bound levels of the site, and a recoil into higher levels counts as loss. The test removes levels and never adds them, since added levels would lie above the top of the site.

<!-- begin truncation -->
![Convergence in the axial levels](images/figV1_truncation.png)

*__Fig. V2.1. Convergence in the axial levels.__ (a) ⟨n⟩ after 10 ms at the optimum of each initial temperature with 38, 42 and 46 axial levels. (b) Its relative change from its value with N = 46.*
<!-- end truncation -->

Removing four levels changes ⟨n⟩ after 10 ms by <!--v:change_below-->0.3<!--/v--> percent, and removing eight by <!--v:change_below8-->1.1<!--/v--> percent (Fig. V2.1b). The fraction of atoms lost in 10 ms is <!--v:lost-->5.7 × 10⁻⁸<!--/v-->. For the initial temperature of 400/60 µK the thermal distribution reaches the top of the site. Removing four levels then changes ⟨n⟩ after 10 ms by <!--v:change_below_hotter-->2.8<!--/v--> percent. This change measures the weight of the highest bound levels and not a truncation of the basis. These levels lie close to the top of the site and tunnel to the neighboring sites.

## Numerical routes

<!-- begin routes -->
![Independent numerical routes](images/figV2_routes.png)

*__Fig. V2.2. Independent numerical routes.__ The relative change of ⟨n⟩ after 10 ms with 16 instead of 8 Gauss–Legendre nodes of the emission pattern and with a Krylov space of 36 instead of 24 vectors. The relative change of the stationary ⟨n⟩ with 29 instead of 20 axial levels. The changes are shown at the optimum of each initial temperature, on a logarithmic scale.*
<!-- end routes -->

The largest relative change of a route is below <!--v:routes_largest-->2 × 10⁻⁶<!--/v-->. [`checks.py`](checks.py) also recomputes ⟨n⟩ after 10 ms at the stored settings of the optimum for 200/30 µK, and requires agreement with the stored value within 10⁻⁶.

One shift-and-invert Krylov space does not reproduce the populations within the tolerance for the curves ⟨n⟩(t) of Figs. 2.3 and 2.4. The time evolution then proceeds in steps, each with its own space ([`core/lindblad.py`](../core/lindblad.py)). This propagation is tested against the dense exponential in [`core/test_lindblad.py`](../core/test_lindblad.py), and for every initial temperature the curve ends within a relative 10⁻⁴ of the directly computed ⟨n⟩ after 10 ms.

## Reproduction

```bash
cd 02_lattice_motion
python run.py      # results/*.json for the initial temperatures of 100/15, 200/30 and 400/60 µK, below 0.2 GB per process, needs the results of chapter 1
python plots.py    # images/ and the generated tables and numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```
