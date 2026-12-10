# 20. Two tones on the acousto-optic modulator

[← All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [Planned chapters](README.md)

**The question.** With one probe frequency, common to all atoms, the narrow resonance meets the red sideband on one circle at most. Two radio-frequency tones of slightly different frequency and free relative amplitude on the acousto-optic modulator of the back-reflection give probes at several two-photon detunings. Can they cool the atoms at two radii at once, against the radial spread of the light shift, and at what cost?

**The physics.** At the distance r the narrow resonance lies ε(r) = δ₊(r) − ω_z(r) − δ_eff(r) above the red sideband, and an atom cools at nearly its full rate only within ±γ₊(r)/2 of ε = 0 ([chapter 8](../08_cloud/details/MODEL.md#the-dressed-states-across-the-core), [Fig. 8.6](../08_cloud/details/SITES.md)). A probe offset by ν moves the cooling condition to the radius where ε(r) = ν, but it then excites the dark state on the carrier, at a rate growing as ν² near the zero of the Fano profile, and each such photon heats by its recoil ([chapter 0, Sect. 0.10](../00_theory/details/RATES.md#010-cooling-and-heating-rates)). In the double pass each passage diffracts on either tone, so that the drive frequencies f₁ and f₂, in the order −1 of the [design page](../DESIGN.md#sign-of-the-acousto-optic-frequency-shift), give three backward components, each with its probe and its F = 2 repumper:

```math
f_A^{(11)} = -2f_1, \qquad f_A^{(12)} = -(f_1 + f_2), \qquad f_A^{(22)} = -2f_2. \qquad (P1)
```

With ξ the ratio of the amplitudes diffracted by the two tones, in the linear regime of the modulator, their powers stand as 1 : 4ξ² : ξ⁴. Their beat modulates the probe intensity at f₂ − f₁ and its double, so that no rotating frame makes the Hamiltonian static.

**The plan.** The base is the model completed in Part IV. The backward beam carries the three components, coherent with the forward tones in each block, and the Hamiltonian, periodic at f₂ − f₁, is integrated as it stands along each trajectory. The drive frequencies and ξ join the settings, searched from the optimum of the base, and the search reports ⟨n⟩ after 10 ms, 1 − P₀, the fraction of atoms lost, the radius where each component cools, and the tolerances to f₂ − f₁ and ξ. With ξ = 0 the code must reproduce the base, with f₂ = f₁ one tone of the summed amplitude, and for an atom at rest the trajectories are compared with a Floquet solution of the master equation.

**What it will tell the experiment.** Whether a second radio-frequency tone, which costs a synthesizer channel and a combiner before a linear amplifier, recovers part of what the cloud loses against one atom on the axis. The test is the spectrum of the backward beam on a scanning Fabry–Pérot cavity, which calibrates ξ, and ⟨n⟩ from the sideband asymmetry against f₂ − f₁.
