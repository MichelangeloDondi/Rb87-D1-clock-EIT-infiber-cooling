# 33. Flat profile of one cooling beam

[← All chapters](../../README.md#chapters) · [Index](../INDEX.md) · [Planned chapters](README.md)

## Research objective

In chapter 8 an atom at rest away from the axis cools much less with the light of the axis than with the light at its own radius. With one 795 nm beam flat across the core, does the cooling condition hold over more radii? Should it be the forward beam or the backward one? The forward beam carries the control and the F = 1 repumper. The backward beam carries the probe and the F = 2 repumper.

## Physical model

In the LP01 mode the light shift of the narrow resonance falls off the axis faster than the red sideband. The cooling condition δ₊ = ω_z then holds on one circle at most ([chapter 8](../../chapters/08_cloud/README.md#the-dressed-states-across-the-core)). With p_c(r) the profile of the control, p(r) that of the lattice and ω_S the Stark shift of the D1 line on the axis, Eq. (2) of chapter 8 gives

```math
\frac{\delta_+(r)}{\omega_z(r)} \simeq \frac{\Omega_c^2}{4\omega_z}\frac{p_c(r)}{p(r)^{1/2}\left\{\Delta + \omega_S\left[1 - p(r)\right]\right\}}. \qquad (P1)
```

For p_c = p the ratio falls monotonically with r. With the forward beam flat, p_c = 1, the ratio falls near the axis only if ω_S exceeds Δ/2. It rises toward the wall, where p(r) vanishes. The narrow resonance then ends above the red sideband there, the opposite of chapter 8. Ω_p/Ω_c falls off the axis as p(r)^{1/2}. The dark state of [Eq. (T.6)](../../theory/dark_states.md#t4-dark-and-bright-states-and-the-interference-of-two-paths) changes along the orbit of a moving atom. With the backward beam flat the light shift falls as in chapter 8. Ω_p/Ω_c grows as p(r)^{−1/2}. This raises the cooling rate toward the wall and saturates the narrow resonance sooner, [Eq. (T.29)](../../theory/cooling_rates.md#t11-cooling-condition-and-cooling-limit). Which effect dominates is not computed yet.

## Numerical protocol

The base is the model of Part IV, every beam in the LP01 mode. In two cases the forward or the backward beam takes the flat profile photographed at 1064 nm ([The measured guided mode](../../chapters/19_guided_mode/README.md)). Each case is searched from the optimum of the base. It reports ⟨n⟩ after 10 ms and 1 − P₀. It also reports the fraction of atoms lost. Finally it reports the offset ε(r) of the narrow resonance against the band ±γ₊(r)/2 of [Fig. 8.6](../../chapters/08_cloud/README.md#cooling-across-the-core). For an atom on the axis, with the flat beam normalized to the intensity of the base there, the code must reproduce the base. For atoms at rest the trajectories are compared with the master equation of the frozen cloud.

## Experimental decision

Which of the two launches is worth shaping, if either. The test is ⟨n⟩ from the sideband asymmetry against the launch of one 795 nm beam, with its profile photographed at the fiber output. The cost is a shaped launch held stable, since a flat top made of several guided modes changes along the fiber.
