# Validation of chapter 3

The numbers of the chapter are compared with refined computations, and two of its approximations with models that remove them. The tables below are generated from [`results/`](results/) by [`plots.py`](plots.py), and [`checks.py`](checks.py) asserts every comparison. Unless stated otherwise, the values refer to the optimum of the default start after 10 ms.

## Truncation of the axial motion

The quoted ⟨n⟩ after 10 ms retains the N = <!--v:N_kept-->46<!--/v--> bound levels of the lattice site (chapter 2); a recoil into higher levels is counted as loss. The test removes levels and never adds them, since added levels would lie above the top of the site.

<!-- begin truncation -->
| N | ⟨n⟩ after 10 ms |
|---|---|
| 38 | 1.6459 × 10⁻³ |
| 42 | 1.6603 × 10⁻³ |
| 46 | 1.6667 × 10⁻³ |
<!-- end truncation -->

*Table V3.1. ⟨n⟩ after 10 ms against the number of axial levels.*

Removing four levels changes ⟨n⟩ after 10 ms by <!--v:change_below-->0.4<!--/v--> percent, and removing eight by <!--v:change_below8-->1.2<!--/v--> percent. The fraction of atoms lost in 10 ms is <!--v:lost-->4.3 × 10⁻⁷<!--/v-->. From the hotter start, whose thermal distribution reaches the top of the site, removing four levels changes ⟨n⟩ after 10 ms by <!--v:change_below_hotter-->2.0<!--/v--> percent; this measures the weight of the highest bound levels, which lie close to the top of the site and tunnel to the neighboring sites, rather than a truncation of the basis.

## Numerical routes

<!-- begin routes -->
| check | result |
|---|---|
| emission pattern with 16 instead of 8 Gauss–Legendre nodes | relative change 5.5 × 10⁻⁹ of ⟨n⟩ after 10 ms |
| Krylov space of 36 instead of 24 vectors | relative change 4.1 × 10⁻⁸ of ⟨n⟩ after 10 ms |
| stationary state at 29 instead of 20 axial levels | relative change 5.1 × 10⁻⁵ of the stationary ⟨n⟩ |
| recomputation of the optimum from the stored settings | agreement within 10⁻⁶ |
<!-- end routes -->

*Table V3.2. Independent numerical routes at the optimum.*

## The approximations of the model

The incoherent treatment of the tones outside the coherent block requires every pair of them, other than the probe–control pair, to be far from a two-photon resonance (Appendix D). At the optimum, the smallest two-photon detuning among these pairs is <!--v:secular-->10<!--/v--> MHz, above the threshold of 5 MHz that the model enforces.

The interference through |1′,0⟩, which chapter 7 adds, is evaluated by placing |1′,0⟩ in the coherent block at the same tones: ⟨n⟩ after 10 ms becomes <!--v:f1_n10-->1.98 × 10⁻³<!--/v-->, against <!--v:n10-->1.67 × 10⁻³<!--/v--> in the model of the chapter, a change of <!--v:f1_change-->+19<!--/v--> percent. The second Λ system, |1,0⟩–|2′,+1⟩–|2,+2⟩, on which the probe and the control are also two-photon resonant at zero field, is not tested in this chapter; chapters 5 and 6 add the field and its dark resonance.

The solver for the block-diagonal density matrix is tested in [`core/test_lindblad.py`](../core/test_lindblad.py) against the solver for the full density matrix.
