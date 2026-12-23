# 37. Two tones on the AOM

[← All chapters](../../README.md#chapters) · [Index](../INDEX.md) · [Planned chapters](README.md)

## Research objective

With one probe frequency common to all atoms, the narrow resonance meets the red sideband only where its offset ε(r) of the next paragraph is zero. At the optimum of chapter 10 this is one circle. The cloud of [chapter 10](../../chapters/10_trajectories/README.md) then cools to several times the occupation of one atom on the axis. Two or three radio-frequency tones of nearby frequencies and free relative amplitudes on the acousto-optic modulator (AOM) of the back-reflection give probes at several two-photon detunings. Can they cool the atoms at several distances from the axis at once? The tones may lie from a few kilohertz to a few megahertz apart. Do their beats cause any unwanted effect? With ions, four-level schemes have widened the band that EIT cooling covers [1, 2].

![Cooling across the fiber core](../../chapters/08_cloud/images/fig6_sites.png)

*__Fig. 8.6 of [chapter 8](../../chapters/08_cloud/README.md#cooling-across-the-core). Cooling across the fiber core.__ (a) ⟨n⟩ after 10 ms of an atom frozen at the distance r from the axis. (b) The offset ε(r) of the narrow resonance from the local red sideband. (c) The radial distribution of the atoms.*

## Physical model

[Sections T.29 to T.33 of the theory](../../theory/two_probe_tones.md) derive the offset, the components and a first estimate of the gain. At the distance r the narrow resonance lies ε(r) = δ₊(r) − ω_z(r) − δ_eff(r) above the red sideband. An atom cools at nearly its full rate only within ±γ₊(r)/2 of ε = 0 ([chapter 8](../../chapters/08_cloud/README.md#the-dressed-states-across-the-core), [Fig. 8.6](../../chapters/08_cloud/README.md#cooling-across-the-core)). A probe offset by ν moves the cooling condition to the radii where ε(r) = ν. Since ε(r) has a minimum near 16 µm, an offset just above it meets two circles. Toward the edge of the cloud the resonance also narrows. In the double pass each passage diffracts on any of the tones. In the order −1 of the [design page](../DESIGN.md#sign-of-the-acousto-optic-frequency-shift), K drive frequencies f_j of amplitudes a_j then give backward components at the sums of two drive frequencies. Each component has its probe and its F = 2 repumper:

```math
f_A^{(ij)} = -(f_i + f_j), \qquad A_{ij} = (2 - \delta_{ij}) a_i a_j, \qquad (P1)
```

The equation holds for each unordered pair i ≤ j of tones in the linear regime of the modulator. A pair of different tones is reached by two paths, one tone in each passage. Its amplitude doubles. Equal sums of different pairs add their amplitudes, as for equally spaced tones. Two tones with the amplitude ratio ξ give three components at −2f₁, −(f₁ + f₂) and −2f₂, with powers that stand as 1 : 4ξ² : ξ⁴.

![The acousto-optic modulator and the double pass of the back-reflection](../../images/modulator_aom.png)

*__Fig. 2 of [the modulators](../MODULATORS.md#the-acousto-optic-modulator). The acousto-optic modulator.__ (a) Bragg diffraction by the sound wave. (b) The double pass. (c) The power fractions of the backward components with one, two and three radio-frequency tones.*

The components beat at the separation Δf of the tones and its multiples, so that no rotating frame makes the Hamiltonian static. Each possible side effect of the beat is a check of the chapter:

1. The backward components travel together along −z with one polarization. Their beat modulates the backward intensity in time, uniformly along the fiber. They form no standing wave with the forward beam, whose polarization and frequencies differ.
2. Each component excites the carrier of the atoms that another cools, off the dark resonance. Each such photon heats by its recoil ([Sect. T.10 of the theory](../../theory/cooling_rates.md#t10-cooling-and-heating-rates)).
3. A separation near ω_z/2π = 301 kHz or its double places the carrier or the blue sideband of one component on the narrow resonance of another.
4. The beat modulates the light shifts of the cooling light, which add to the radial potential of the lattice. A separation near twice a radial frequency, about 6.7 kHz on the axis, drives the radial motion parametrically.
5. The F = 2 repumpers carry most of the backward power and shift the clock states by a few kilohertz ([chapter 8](../../chapters/08_cloud/README.md#clock-state-light-shifts-and-scattering)). Their beat makes the two-photon detuning δ_eff oscillate at Δf.
6. Near zero field the two-photon resonance of the second Λ system lies about 82 kHz from that of the clock pair at the optimum of chapter 7 ([Design choices](../DESIGN.md#sign-of-the-field)). A component at that offset gives it a probe of its own, which may cool its atoms or heat them.
7. At a separation of a few megahertz the extra components scatter and shift the clock states as off-resonant probes and F = 2 repumpers do.
8. The combiner, the amplifier and the AOM add intermodulation products, such as 2f₁ − f₂.

## Numerical protocol

The base is chapter 10, with its cloud and its quantum trajectories along the radial orbits. The code takes the backward beam as the set of components of Eq. (P1), coherent with the forward tones in each block. For one atom at rest the density matrix after N periods of the beat follows from the propagator P over one period,

```math
\rho(N/\Delta f) = P^{N}\rho(0). \qquad (P2)
```

Along each trajectory the code integrates step by step. The radial force gains the light shifts of the cooling light, so that a parametric drive of the radial motion can appear. With ξ = 0 or f₂ = f₁ the code must return one tone. At separations far above the width of the narrow resonance the result must approach that of independent components.

1. One atom on the axis and the frozen cloud of [chapter 8](../../chapters/08_cloud/README.md) are computed at the settings of chapter 10 with one tone added. The maps of ⟨n⟩ after 10 ms run against ξ and against Δf from 1 kHz to 10 MHz. They show where each of the effects 2 to 7 occurs.
2. The same is done for three equally spaced tones, with their two amplitude ratios.
3. In the frozen cloud the settings are searched for one tone and for each chosen spectrum, from the same start with the same steps. A gain measured at the settings of chapter 10 would also count the move toward the optimum of the model itself.
4. The trajectories of chapter 10 follow each optimum from the same initial atoms. The gain is the ratio of the one-tone to the two-tone ⟨n⟩ after 10 ms, with its paired uncertainty, the survival and P₀.

## Experimental decision

Whether a second or a third radio-frequency tone brings the cloud closer to one atom on the axis. A tone costs a synthesizer channel and a combiner before a linear amplifier. It also tells which separations to use and which to avoid. A heterodyne beat of the backward beam with the laser on a spectrum analyzer resolves the components. It calibrates ξ, at kilohertz separations as well. The ratio of the red to the blue sideband measures ⟨n⟩ against Δf.

## References

1. N. Scharnhorst, J. Cerrillo, J. Kramer, I. D. Leroux, J. B. Wübbena, A. Retzker, and P. O. Schmidt, Phys. Rev. A **98**, 023424 (2018).
2. L. Feng, W. L. Tan, A. De, A. Menon, A. Chu, G. Pagano, and C. Monroe, Phys. Rev. Lett. **125**, 053001 (2020).
