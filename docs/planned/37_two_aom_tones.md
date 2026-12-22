# 37. Two tones on the AOM

[← All chapters](../../README.md#chapters) · [Index](../INDEX.md) · [Planned chapters](README.md)

**Research objective.** With one probe frequency common to all atoms, the narrow resonance meets the red sideband only where its offset ε(r) of the next paragraph is zero. At the optimum of chapter 10 this is one circle. The cloud of [chapter 10](../../chapters/10_trajectories/README.md) then cools to several times the occupation of one atom on the axis. Two or three radio-frequency tones of nearby frequencies and free relative amplitudes on the acousto-optic modulator (AOM) of the back-reflection give probes at several two-photon detunings. Can they cool the atoms at several distances from the axis at once? The tones may lie a few kilohertz to a few hundred kilohertz apart. That spans the width of the narrow resonance (tens of kilohertz) and the spread of its offset from the red sideband across the cloud. They may also lie a few megahertz apart. Do the beats of the tones cause any unwanted effect? With ions, four-level schemes have widened the band that EIT cooling covers [1, 2].

**Physical model.** At the distance r the narrow resonance lies ε(r) = δ₊(r) − ω_z(r) − δ_eff(r) above the red sideband. An atom cools at nearly its full rate only within ±γ₊(r)/2 of ε = 0 ([chapter 8](../../chapters/08_cloud/README.md#the-dressed-states-across-the-core), [Fig. 8.6](../../chapters/08_cloud/README.md#cooling-across-the-core)). A probe offset by ν moves the cooling condition to the radii where ε(r) = ν. Since ε(r) has a minimum near 16 µm, an offset just above it meets two circles. Toward the edge of the cloud the resonance also narrows. In the double pass each passage diffracts on any of the tones. In the order −1 of the [design page](../DESIGN.md#sign-of-the-acousto-optic-frequency-shift), K drive frequencies f_j of amplitudes a_j then give backward components at the sums of two drive frequencies. Each component has its probe and its F = 2 repumper:

```math
f_A^{(ij)} = -(f_i + f_j), \qquad A_{ij} = (2 - \delta_{ij}) a_i a_j, \qquad (P1)
```

The equation holds for each unordered pair i ≤ j of tones in the linear regime of the modulator. A pair of different tones is reached by two paths, one tone in each passage. Its amplitude doubles. Equal sums of different pairs add their amplitudes, as for equally spaced tones. Two tones with the amplitude ratio ξ give three components. They lie at −2f₁, −(f₁ + f₂) and −2f₂. Their powers stand as 1 : 4ξ² : ξ⁴. Three equally spaced tones give five components. The components beat at the separation Δf of the tones and its multiples, so that no rotating frame makes the Hamiltonian static. Each possible side effect of the beat is a check of the chapter:

| Check | Effect of the beat frequency |
| --- | --- |
| 1. No standing wave | The backward components travel together along −z with one polarization. Their beat modulates the backward intensity in time, uniformly along the fiber (its spatial period c/Δf is 300 m at 1 MHz). They form no standing wave with the forward beam, whose polarization and frequencies differ ([Design choices](../DESIGN.md#back-reflection-and-the-acousto-optic-frequency-shift)). |
| 2. Carrier excitation | Each component excites the carrier of the atoms that another cools, off the dark resonance. The rate grows as ν² near the zero of the Fano profile. Each such photon heats by its recoil ([Sect. T.10 of the theory](../../theory/cooling_rates.md#t10-cooling-and-heating-rates)). |
| 3. Axial resonances | A separation near ω_z/2π = 301 kHz or its double places the carrier or the blue sideband of one component on the narrow resonance that another places at the red sideband. |
| 4. Radial resonances | The beat modulates the light shifts of the cooling light. These add to the radial potential of the lattice. A separation near twice a radial frequency drives the radial motion parametrically. That frequency is about 6.7 kHz on the axis, and less for the atoms that explore the anharmonic edge of the core. |
| 5. Light shift of the beating repumpers | The F = 2 repumpers carry most of the backward power and shift the clock states by a few kilohertz ([chapter 8](../../chapters/08_cloud/README.md#clock-state-light-shifts-and-scattering)). Their beat makes the two-photon detuning δ_eff oscillate at Δf. |
| 6. The second Λ system | Near zero field, its two-photon resonance lies about 82 kHz from that of the clock pair at the optimum of chapter 7 ([Design choices](../DESIGN.md#sign-of-the-field)). A component at that offset gives it a probe of its own, which may cool its atoms or heat them. |
| 7. Components far apart | At a separation of a few megahertz, far from every two-photon resonance, the extra components scatter and shift the clock states as off-resonant probes and F = 2 repumpers do. |
| 8. Imperfections of the source | The combiner, the amplifier and the AOM at a high diffraction efficiency add intermodulation products, such as 2f₁ − f₂. The deflection of the AOM changes with the drive frequency by λΔf/v_s, with v_s the speed of sound in its crystal. A cat's-eye double pass returns this deflection to the incoming path. |

**Numerical protocol.** The base is chapter 10, the reference design. The computation keeps its cloud and its quantum trajectories along the radial orbits. The code takes the backward beam as the set of components of Eq. (P1), coherent with the forward tones in each block. It integrates the master equation with the time-periodic Hamiltonian as it stands. For one atom at rest it uses the propagator over one period of the beat, raised to the number of periods in 10 ms. Along each trajectory it integrates step by step. The radial force of chapter 10 gains the light shifts of the 795 nm light, so that a parametric drive of the radial motion can appear. Each test is shown to fail when the error it targets is introduced.

- With ξ = 0 the code reproduces chapter 10.
- With f₂ = f₁ it gives one tone of the summed amplitude.
- For an atom at rest the propagator over one period agrees with a Floquet solution of the master equation.
- At separations far above the width of the narrow resonance the result approaches that of independent components.
- With the light shifts made ten times larger, a separation of twice the radial frequency heats the radial motion. A separation far from it does not.

The steps:

| Step | Content |
| --- | --- |
| 1 | One atom on the axis and the frozen cloud of [chapter 8](../../chapters/08_cloud/README.md), at the settings of chapter 10 with one tone added. The output is ⟨n⟩ after 10 ms against Δf, on a logarithmic scale from 1 kHz to 10 MHz, and against ξ. The maps locate the useful separations and show each of the effects 2 to 7 where it occurs. |
| 2 | The same for three equally spaced tones, with their two amplitude ratios. |
| 3 | Chapter 10's trajectories at the best points of the maps. Then a search from the optimum of chapter 10 over its settings, the separations and the amplitude ratios. The search reports ⟨n⟩ after 10 ms, 1 − P₀, the fraction of atoms lost, the radius where each component cools, the radial energy of the atoms against time, and the tolerances to Δf and ξ. |

Each comparison sets two optima of one model side by side. In the frozen cloud of chapter 8 the settings of chapter 10 are searched for one tone and for each chosen two-tone spectrum. A two-tone spectrum holds its separation and amplitude ratio during its search, and every search uses the same start and the same steps. A gain measured from the settings of chapter 10 would also count the move toward the optimum of the model itself. The trajectories of chapter 10 then follow each optimum from the same initial atoms. The gain is the ratio of the one-tone to the two-tone ⟨n⟩ after 10 ms. It is reported with its paired uncertainty, the survival and P₀. If the gain is resolved and the survival holds, the chapters that follow keep the tones in the reference design.

**Experimental decision.** Whether a second or a third radio-frequency tone brings the cloud closer to one atom on the axis. A tone costs a synthesizer channel and a combiner before a linear amplifier. It also tells which separations to use and which to avoid. A heterodyne beat of the backward beam with the laser on a spectrum analyzer resolves the components. It calibrates ξ, at kilohertz separations as well. The ratio of the red to the blue sideband measures ⟨n⟩ against Δf.

## References

1. N. Scharnhorst, J. Cerrillo, J. Kramer, I. D. Leroux, J. B. Wübbena, A. Retzker, and P. O. Schmidt, Phys. Rev. A **98**, 023424 (2018).
2. L. Feng, W. L. Tan, A. De, A. Menon, A. Chu, G. Pagano, and C. Monroe, Phys. Rev. Lett. **125**, 053001 (2020).
