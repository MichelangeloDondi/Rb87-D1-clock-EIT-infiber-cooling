# Appendix 26. An optically thick cloud

<!-- begin nav -->
[← 25. Lattice in the LP₀₂ mode](../25_lp02_lattice/README.md) · [26. An optically thick cloud](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [27. Dark states and standing waves →](../27_dark_states/README.md)
<!-- end nav -->

**Contents:**
<!-- begin contents -->
**Contents:** [A. The photons of one atom](#a-the-photons-of-one-atom) · [B. The march through the cloud](#b-the-march-through-the-cloud)
<!-- end contents -->

## A. The photons of one atom

A decay that ends in F = 1 adds one atom to F = 1, and a photon taken from the light on F = 1 removes one. The number N₁ of atoms in F = 1 therefore changes as

```math
\frac{dN_1}{dt} = \gamma_1 - w_1, \qquad (A1)
```

with γ₁ the rate of the decays into F = 1 and w₁ that of the photons taken from the light on F = 1, less those that this light gains by stimulated emission. The relation holds for coherent superpositions as well. N₁ changes by less than one per atom in the whole cooling, so that the decays into F = 1 count the photons taken from this light. The trajectories count these decays.

The probe and the repumper on F = 1 both belong to this light. With the probe at the power f an atom needs the time t = τ/f for the state that it has at full power after τ. In this state it takes photons from the probe at the rate f dW_p/dτ and from the other light at a rate that does not depend on f. The integral over the time gives [Eq. (26.1)](README.md#the-light-along-the-cloud). The clouds at full power and at a quarter of it then give

```math
W_0(\tau) = \frac{W(\tau, \tfrac{1}{4}) - W(\tau, 1)}{3}, \qquad W_\mathrm{p}(\tau) = W(\tau, 1) - W_0(\tau). \qquad (A2)
```

<!-- begin budget -->
| Cloud | photons of the probe per ms | taken by a cold atom per ms | N_c | atoms for the optical depth 100 |
|---|---|---|---|---|
| D2 line, clock pair, second EOM tone | 1.0 × 10⁷ | 1.4 | 7.3 × 10⁶ | 2.8 × 10⁶ |
| D2 line, stretched pair | 1.7 × 10⁶ | 0.67 | 2.6 × 10⁶ | 5.9 × 10⁵ |
| D1 line, clock pair, no pump | 1.9 × 10⁷ | 0.43 | 4.3 × 10⁷ | 3.4 × 10⁶ |
| D1 line, stretched pair | 5.0 × 10⁶ | 0.35 | 1.4 × 10⁷ | 5.7 × 10⁵ |
| D1 line, clock pair, pump laser | 1.9 × 10⁷ | 0.32 | 5.7 × 10⁷ | 3.4 × 10⁶ |
| D1 line, clock pair, second EOM tone | 1.9 × 10⁷ | 0.22 | 8.5 × 10⁷ | 3.4 × 10⁶ |
<!-- end budget -->

*Table 26.1. The probe and one cold atom of each cloud.*

## B. The march through the cloud

The cloud is cut into <!--v:slices-->200<!--/v--> slices of equal numbers of atoms and followed in steps of <!--v:step-->0.02<!--/v--> ms. In each step the slice takes the share 1 − exp(−k) of the light that enters it, with k the photons that its atoms take per unit time from a probe of the design over the photons in this probe. Its atoms see the mean power within the slice and gain the effective time f dt.

⟨n⟩ of a slice is that of the clouds at a quarter, once and twice the power of the probe, at the effective time of the slice and linear in the logarithm of the power between them. From 7 ms on it is their mean between 7 and 15 ms, which fluctuates less. A weaker probe is thus given the ⟨n⟩ at which it settles.

For a probe from both ends in turn each slice sees the mean of the two directions. The turns must be shorter than the few milliseconds of the cooling.
