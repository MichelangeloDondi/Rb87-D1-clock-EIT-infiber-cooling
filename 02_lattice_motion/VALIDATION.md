# Validation of chapter 2

Each number of the chapter is compared with a refined computation or with an independent one. The tables below are generated from [`results/`](results/) by [`plots.py`](plots.py), and [`checks.py`](checks.py) asserts every comparison. Unless stated otherwise, the values refer to the optimum of the default start after 10 ms.

## The spectrum of the site

The tests of [`core/test_motion.py`](../core/test_motion.py) compare the spectrum of the site with perturbation theory and with a larger basis. For n ≤ 6 the red sidebands agree with ħω_z − nE_r, Eq. (A2), within <!--v:pert_dev-->0.40<!--/v--> kHz. The N = <!--v:N_lattice-->46<!--/v--> kept levels, selected as those converged within 1 Hz in a basis one and a half times as large as the one used, remain so in a basis twice as large, their number agrees with the semiclassical count within two, and the recoil operator of the position grid reproduces the exact matrix elements in the harmonic basis to 10⁻¹⁰.

## Truncation of the axial motion

The quoted ⟨n⟩ after 10 ms retains the N = <!--v:N_kept-->46<!--/v--> bound levels of the site; a recoil into higher levels is counted as loss. The test removes levels and never adds them, since added levels would lie above the top of the site.

<!-- begin truncation -->
| N | ⟨n⟩ after 10 ms |
|---|---|
| 38 | 8.1625 × 10⁻⁴ |
| 42 | 8.2285 × 10⁻⁴ |
| 46 | 8.2521 × 10⁻⁴ |
<!-- end truncation -->

*Table V2.1. ⟨n⟩ after 10 ms against the number of axial levels.*

Removing four levels changes ⟨n⟩ after 10 ms by <!--v:change_below-->0.3<!--/v--> percent, and removing eight by <!--v:change_below8-->1.1<!--/v--> percent. The fraction of atoms lost in 10 ms is <!--v:lost-->5.7 × 10⁻⁸<!--/v-->. From the hotter start, whose thermal distribution reaches the top of the site, removing four levels changes ⟨n⟩ after 10 ms by <!--v:change_below_hotter-->2.8<!--/v--> percent; this measures the weight of the highest bound levels, which lie close to the top of the site and tunnel to the neighboring sites, rather than a truncation of the basis.

## Numerical routes

<!-- begin routes -->
| check | result |
|---|---|
| emission pattern with 16 instead of 8 Gauss–Legendre nodes | relative change 8.8 × 10⁻⁹ of ⟨n⟩ after 10 ms |
| Krylov space of 36 instead of 24 vectors | relative change 3.2 × 10⁻⁸ of ⟨n⟩ after 10 ms |
| stationary state at 29 instead of 20 axial levels | relative change 7.0 × 10⁻⁷ of the stationary ⟨n⟩ |
| recomputation of the optimum from the stored settings | agreement within 10⁻⁶ |
<!-- end routes -->

*Table V2.2. Independent numerical routes at the optimum.*

For the curves ⟨n⟩(t) of Figs. 2.3 and 2.4, where one shift-and-invert Krylov space does not reproduce the populations within the tolerance, the time evolution proceeds in steps, each with its own space ([`core/lindblad.py`](../core/lindblad.py)). This propagation is tested against the dense exponential in [`core/test_lindblad.py`](../core/test_lindblad.py), and for every start the curve ends within a relative 10⁻⁴ of the directly computed ⟨n⟩ after 10 ms.
